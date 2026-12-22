/*
 * aequalyn-labwc-workspaces -- real labwc workspace state for the Aequalyn shell.
 *
 * labwc has no IPC.  It does implement the standard ext-workspace-v1 protocol
 * (wired into wlroots), which exposes every workspace, its active state, and an
 * `activate` request.  This helper is the bridge:
 *
 *   aequalyn-labwc-workspaces state   one-shot JSON state (debug / fallback)
 *   aequalyn-labwc-workspaces watch   stream one JSON line per compositor change
 *   aequalyn-labwc-workspaces goto N  activate workspace N (1-based index/name)
 *
 * Using this instead of synthesising Super+N with `wtype` means workspace
 * switching works even when wtype is not installed, and the shell can observe
 * changes made by labwc itself (keyboard keybinds, etc.) instead of keeping a
 * stale in-process guess.
 */
#define _GNU_SOURCE
#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <wayland-client.h>
#include "ext-workspace-client.h"

struct ws {
	struct wl_list link;
	struct ext_workspace_handle_v1 *handle;
	char *id;
	char *name;
	uint32_t state;
	uint32_t caps;
	int index;
};

static struct wl_list wss;
static struct ext_workspace_manager_v1 *manager;
static int done_count;
static int watch_mode;

static void json_string(const char *s) {
	putchar('"');
	for (; s && *s; s++) {
		unsigned char c = (unsigned char)*s;
		if (c == '"' || c == '\\') {
			putchar('\\');
			putchar(c);
		} else if (c < 0x20) {
			printf("\\u%04x", c);
		} else {
			putchar(c);
		}
	}
	putchar('"');
}

static void print_state(void) {
	printf("{\"workspaces\":[");
	int first = 1;
	struct ws *w;
	wl_list_for_each(w, &wss, link) {
		if (!first) {
			putchar(',');
		}
		first = 0;
		printf("{\"id\":%d,\"idx\":%d,\"active\":%s,\"urgent\":%s,\"name\":",
			w->index, w->index,
			(w->state & EXT_WORKSPACE_HANDLE_V1_STATE_ACTIVE) ? "true" : "false",
			(w->state & EXT_WORKSPACE_HANDLE_V1_STATE_URGENT) ? "true" : "false");
		json_string(w->name ? w->name : "");
		putchar('}');
	}
	printf("]}\n");
	fflush(stdout);
}

static void ws_id(void *data, struct ext_workspace_handle_v1 *h, const char *id) {
	struct ws *w = data;
	(void)h;
	free(w->id);
	w->id = id ? strdup(id) : NULL;
}

static void ws_name(void *data, struct ext_workspace_handle_v1 *h, const char *name) {
	struct ws *w = data;
	(void)h;
	free(w->name);
	w->name = name ? strdup(name) : NULL;
}

static void ws_coordinates(void *data, struct ext_workspace_handle_v1 *h, struct wl_array *c) {
	(void)data; (void)h; (void)c;
}

static void ws_state(void *data, struct ext_workspace_handle_v1 *h, uint32_t state) {
	struct ws *w = data;
	(void)h;
	w->state = state;
}

static void ws_capabilities(void *data, struct ext_workspace_handle_v1 *h, uint32_t caps) {
	struct ws *w = data;
	(void)h;
	w->caps = caps;
}

static void ws_removed(void *data, struct ext_workspace_handle_v1 *h) {
	(void)data; (void)h;
}

static const struct ext_workspace_handle_v1_listener ws_listener = {
	.id = ws_id,
	.name = ws_name,
	.coordinates = ws_coordinates,
	.state = ws_state,
	.capabilities = ws_capabilities,
	.removed = ws_removed,
};

static void mgr_group(void *data, struct ext_workspace_manager_v1 *m, struct ext_workspace_group_handle_v1 *g) {
	(void)data; (void)m; (void)g;
}

static void mgr_workspace(void *data, struct ext_workspace_manager_v1 *m, struct ext_workspace_handle_v1 *h) {
	(void)data; (void)m;
	struct ws *w = calloc(1, sizeof(*w));
	if (!w) {
		return;
	}
	w->handle = h;
	w->index = wl_list_length(&wss) + 1;
	wl_list_insert(wss.prev, &w->link);
	ext_workspace_handle_v1_add_listener(h, &ws_listener, w);
}

static void mgr_done(void *data, struct ext_workspace_manager_v1 *m) {
	(void)data; (void)m;
	done_count++;
	if (watch_mode) {
		print_state();
	}
}

static void mgr_finished(void *data, struct ext_workspace_manager_v1 *m) {
	(void)data; (void)m;
	exit(0);
}

static const struct ext_workspace_manager_v1_listener mgr_listener = {
	.workspace_group = mgr_group,
	.workspace = mgr_workspace,
	.done = mgr_done,
	.finished = mgr_finished,
};

static void reg_global(void *data, struct wl_registry *reg, uint32_t name,
		const char *iface, uint32_t version) {
	(void)data; (void)version;
	if (!strcmp(iface, ext_workspace_manager_v1_interface.name)) {
		manager = wl_registry_bind(reg, name, &ext_workspace_manager_v1_interface, 1);
		ext_workspace_manager_v1_add_listener(manager, &mgr_listener, NULL);
	}
}

static void reg_global_remove(void *data, struct wl_registry *reg, uint32_t name) {
	(void)data; (void)reg; (void)name;
}

static const struct wl_registry_listener reg_listener = {
	.global = reg_global,
	.global_remove = reg_global_remove,
};

static void wait_first_done(struct wl_display *dpy) {
	int guard = 0;
	while (!done_count && guard++ < 100) {
		if (wl_display_roundtrip(dpy) < 0) {
			break;
		}
	}
}

static struct ws *find_workspace(const char *target) {
	if (!target || !*target) {
		return NULL;
	}
	int want = atoi(target);
	struct ws *w;
	wl_list_for_each(w, &wss, link) {
		if (w->name && !strcmp(w->name, target)) {
			return w;
		}
		if (w->id && !strcmp(w->id, target)) {
			return w;
		}
		if (want > 0 && want == w->index) {
			return w;
		}
	}
	return NULL;
}

int main(int argc, char **argv) {
	if (argc > 1 && (!strcmp(argv[1], "-h") || !strcmp(argv[1], "--help"))) {
		puts("usage: aequalyn-labwc-workspaces <state|watch|goto N>\n"
		     "  state    one-shot JSON workspace state (the default)\n"
		     "  watch    stream one JSON line per compositor change\n"
		     "  goto N   activate workspace N (1-based index or name)");
		return 0;
	}
	const char *cmd = argc > 1 ? argv[1] : "state";

	wl_list_init(&wss);
	struct wl_display *dpy = wl_display_connect(NULL);
	if (!dpy) {
		fprintf(stderr, "aequalyn-labwc-workspaces: no Wayland display\n");
		return 1;
	}
	struct wl_registry *reg = wl_display_get_registry(dpy);
	wl_registry_add_listener(reg, &reg_listener, NULL);
	wait_first_done(dpy);

	if (!manager) {
		fprintf(stderr, "aequalyn-labwc-workspaces: ext_workspace_manager_v1 not advertised\n");
		return 2;
	}

	if (!strcmp(cmd, "watch")) {
		watch_mode = 1;
		if (done_count) {
			print_state();
		}
		while (wl_display_dispatch(dpy) >= 0) {
			/* listeners print on every done event */
		}
		return 0;
	}

	if (!strcmp(cmd, "goto")) {
		if (argc < 3) {
			fprintf(stderr, "usage: aequalyn-labwc-workspaces goto N\n");
			return 2;
		}
		struct ws *w = find_workspace(argv[2]);
		if (!w) {
			fprintf(stderr, "aequalyn-labwc-workspaces: no workspace '%s'\n", argv[2]);
			return 3;
		}
		if (w->state & EXT_WORKSPACE_HANDLE_V1_STATE_ACTIVE) {
			return 0;
		}
		ext_workspace_handle_v1_activate(w->handle);
		ext_workspace_manager_v1_commit(manager);
		wl_display_flush(dpy);
		for (int i = 0; i < 200; i++) {
			if (wl_display_roundtrip(dpy) < 0) {
				break;
			}
			if (w->state & EXT_WORKSPACE_HANDLE_V1_STATE_ACTIVE) {
				return 0;
			}
			usleep(10000);
		}
		fprintf(stderr, "aequalyn-labwc-workspaces: workspace '%s' did not activate\n", argv[2]);
		return 4;
	}

	print_state();
	return 0;
}
