/* aequalyn-labwc-border -- live window borders on labwc.
 *
 * labwc paints a window's border as four plain rectangles and has no moving colours. This is
 * loaded into labwc when the session starts (LD_PRELOAD, aequalyn-session, only while live
 * window borders are on). It notes the four rectangles of each focused border as labwc makes
 * them and lays short pieces over them, in the same place of the scene, so they move, hide and
 * go away with the window. labwc's own border stays underneath, untouched.
 *
 * What to paint comes from $XDG_RUNTIME_DIR/aequalyn/window-border, one line:
 *     off
 *     flow|run <seconds a turn> <pictures a second> <#rrggbb> [<#rrggbb> ...]
 * Nothing runs while it says off, or is not there.
 *
 * It uses wlroots' scene structures, so it belongs to one wlroots series (its file name says
 * which); aequalyn-window-border only loads it into a labwc of the same one.
 */
#define _GNU_SOURCE
#define WLR_USE_UNSTABLE
#include <dlfcn.h>
#include <fcntl.h>
#include <limits.h>
#include <math.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/inotify.h>
#include <sys/stat.h>
#include <time.h>
#include <unistd.h>
#include <wayland-server-core.h>
#include <wlr/types/wlr_scene.h>

#define MAX_COLOURS 10
#define MAX_PIECES 400

struct piece {
	struct wlr_scene_rect *rect;
	float at; /* where on the way round, 0 to 1 */
};

struct border {
	struct wl_list link;
	struct wlr_scene_tree *tree;
	struct wlr_scene_rect *side[4]; /* left, right, bottom, top: labwc's order */
	int box[4][4];                  /* x, y, width, height the pieces were cut for */
	struct piece *pieces;
	int count;
	struct wl_listener destroy;
};

static struct wl_list borders;
static struct wl_event_source *timer;
static struct wl_event_loop *loop;
static char dir[PATH_MAX - 32];

static enum { OFF, FLOW, RUN } kind = OFF;
static double turn = 8;
static int pictures = 30;
static float colours[MAX_COLOURS][3];
static int colour_count;

/* the rectangles labwc is making now, until four of them prove to be a border */
static struct {
	struct wlr_scene_tree *tree;
	const float *colour;
	struct wlr_scene_rect *side[4];
	int count;
} making;

/* ---- the pieces ---------------------------------------------------------------------- */

static void drop_pieces(struct border *b)
{
	for (int i = 0; i < b->count; i++) {
		wlr_scene_node_destroy(&b->pieces[i].rect->node);
	}
	free(b->pieces);
	b->pieces = NULL;
	b->count = 0;
}

static void handle_destroy(struct wl_listener *listener, void *data)
{
	(void)data;
	struct border *b = wl_container_of(listener, b, destroy);
	/* the tree takes its rectangles with it, the pieces too */
	wl_list_remove(&b->destroy.link);
	wl_list_remove(&b->link);
	free(b->pieces);
	free(b);
}

static bool shown(struct wlr_scene_node *node)
{
	for (;;) {
		if (!node->enabled) {
			return false;
		}
		if (!node->parent) {
			return true;
		}
		node = &node->parent->node;
	}
}

static struct wlr_scene_rect *(*make_rect)(struct wlr_scene_tree *, int, int, const float *);

/* the way round the frame, clockwise from its top left corner, 0 to 1 */
static void add(struct border *b, int x, int y, int width, int height, float at)
{
	if (b->count == MAX_PIECES || width <= 0 || height <= 0) {
		return;
	}
	struct wlr_scene_rect *rect = make_rect(b->tree, width, height, b->side[0]->color);
	if (!rect) {
		return;
	}
	wlr_scene_node_set_position(&rect->node, x, y);
	b->pieces[b->count++] = (struct piece){ .rect = rect, .at = at };
}

/* labwc's border is one pixel thick unless a theme says otherwise, and nobody sees a light on
 * that: the pieces are at least this thick, and what they have more is outside the window */
#define THICK 3

static void cut(struct border *b)
{
	int box[4][4];
	for (int i = 0; i < 4; i++) {
		const struct wlr_scene_rect *r = b->side[i];
		const int now[4] = { r->node.x, r->node.y, r->width, r->height };
		memcpy(box[i], now, sizeof(now));
	}
	if (b->count && !memcmp(box, b->box, sizeof(box))) {
		return;
	}
	drop_pieces(b);
	memcpy(b->box, box, sizeof(box));

	/* the frame all four sides make: the bottom has its whole width, the top its height */
	const int own = box[0][2];
	const int thick = own > THICK ? own : THICK, more = thick - own;
	const int left = box[2][0] - more, top = box[3][1] - more;
	const int width = box[2][2] + 2 * more, height = box[2][1] + box[2][3] + more - top;
	if (box[2][2] <= 0 || height <= 0 || own <= 0) {
		return;
	}
	const float round = 2.0f * (width + height);
	int step = round / 180;
	step = step < 6 ? 6 : step;
	b->pieces = calloc(MAX_PIECES, sizeof(*b->pieces));
	if (!b->pieces) {
		return;
	}
	/* the top ends where the title's round corners begin; without them it is as wide as the
	 * frame, or as what is between the sides */
	int corner = box[3][0] - box[2][0];
	corner = corner > own && box[3][2] > 0 ? corner + more : 0;
	for (int x = corner; x < width - corner; x += step) {
		const int size = width - corner - x < step ? width - corner - x : step;
		add(b, left + x, top, size, thick, (x + size / 2.0f) / round);
	}
	/* the corners: small squares along a quarter of a circle */
	const float r = corner - thick / 2.0f;
	const int dots = corner ? (int)ceilf(r * 1.5708f) : 0;
	for (int i = 0; i < dots; i++) {
		const float angle = 1.5708f * (i + 0.5f) / dots;
		const float dx = corner - r * sinf(angle), dy = corner - r * cosf(angle);
		const int y = top + (int)lroundf(dy - thick / 2.0f);
		/* right: from the top down; left: from the side up to the top */
		add(b, left + width - (int)lroundf(dx + thick / 2.0f), y, thick, thick,
			(width - dx + dy) / round);
		add(b, left + (int)lroundf(dx - thick / 2.0f), y, thick, thick,
			fmodf((round - dy + dx) / round, 1));
	}
	const int from = corner ? corner : thick;
	for (int y = from; y < height - thick; y += step) {
		const int size = height - thick - y < step ? height - thick - y : step;
		add(b, left + width - thick, top + y, thick, size, (width + y + size / 2.0f) / round);
		add(b, left, top + y, thick, size, (round - y - size / 2.0f) / round);
	}
	for (int x = 0; x < width; x += step) {
		const int size = width - x < step ? width - x : step;
		add(b, left + x, top + height - thick, size, thick,
			(2 * width + height - x - size / 2.0f) / round);
	}
}

static void colour_at(float at, double now, float out[4])
{
	const float phase = (float)fmod(now / turn, 1.0);
	float p = at - phase;
	p -= floorf(p);
	out[3] = 1;
	if (kind == RUN) {
		/* the theme's colour, and a light with a tail behind it */
		const float tail = p > 0.72f ? (p - 0.72f) / 0.28f : 0;
		const float light = tail * tail * 0.85f;
		for (int c = 0; c < 3; c++) {
			out[c] = colours[0][c] + (1 - colours[0][c]) * light;
		}
		return;
	}
	const float place = p * colour_count;
	const int one = (int)place % colour_count, two = (one + 1) % colour_count;
	const float mix = place - floorf(place);
	for (int c = 0; c < 3; c++) {
		out[c] = colours[one][c] + (colours[two][c] - colours[one][c]) * mix;
	}
}

static int paint(void *data)
{
	(void)data;
	struct border *b;
	struct timespec ts;
	clock_gettime(CLOCK_MONOTONIC, &ts);
	const double now = ts.tv_sec % 86400 + ts.tv_nsec / 1e9;
	wl_list_for_each(b, &borders, link) {
		if (kind == OFF || !shown(&b->tree->node)) {
			if (b->count) {
				drop_pieces(b);
			}
			continue;
		}
		cut(b);
		for (int i = 0; i < b->count; i++) {
			float colour[4];
			colour_at(b->pieces[i].at, now, colour);
			wlr_scene_rect_set_color(b->pieces[i].rect, colour);
		}
	}
	if (timer) {
		wl_event_source_timer_update(timer, kind == OFF ? 0 : 1000 / pictures);
	}
	return 0;
}

/* ---- what to paint ------------------------------------------------------------------- */

static void read_state(void)
{
	char path[PATH_MAX], line[256] = "", name[16] = "";
	int used = 0;
	snprintf(path, sizeof(path), "%s/window-border", dir);
	FILE *f = fopen(path, "re");
	if (f) {
		if (!fgets(line, sizeof(line), f)) {
			line[0] = 0;
		}
		fclose(f);
	}
	double seconds = 0;
	int rate = 0;
	kind = OFF;
	if (sscanf(line, "%15s %lf %d%n", name, &seconds, &rate, &used) == 3) {
		colour_count = 0;
		const char *at = line + used;
		unsigned r, g, bl;
		int n = 0;
		while (colour_count < MAX_COLOURS
				&& sscanf(at, " #%2x%2x%2x%n", &r, &g, &bl, &n) == 3) {
			colours[colour_count][0] = r / 255.0f;
			colours[colour_count][1] = g / 255.0f;
			colours[colour_count][2] = bl / 255.0f;
			colour_count++;
			at += n;
		}
		if (colour_count && seconds >= 0.5 && rate > 0) {
			turn = seconds;
			pictures = rate > 60 ? 60 : rate;
			kind = !strcmp(name, "flow") ? FLOW : !strcmp(name, "run") ? RUN : OFF;
		}
	}
	paint(NULL);
}

static int handle_change(int fd, uint32_t mask, void *data)
{
	(void)mask;
	(void)data;
	char buf[4096] __attribute__((aligned(__alignof__(struct inotify_event))));
	bool ours = false;
	ssize_t n;
	while ((n = read(fd, buf, sizeof(buf))) > 0) {
		for (char *p = buf; p < buf + n;) {
			const struct inotify_event *ev = (const struct inotify_event *)p;
			ours = ours || (ev->len && !strcmp(ev->name, "window-border"));
			p += sizeof(*ev) + ev->len;
		}
	}
	if (ours) {
		read_state();
	}
	return 0;
}

static void begin(void)
{
	const char *run = getenv("XDG_RUNTIME_DIR");
	if (timer || !loop || !run || strlen(run) > 1024) {
		return;
	}
	snprintf(dir, sizeof(dir), "%s/aequalyn", run);
	mkdir(dir, 0700);
	int fd = inotify_init1(IN_NONBLOCK | IN_CLOEXEC);
	if (fd < 0 || inotify_add_watch(fd, dir, IN_CLOSE_WRITE | IN_MOVED_TO | IN_DELETE) < 0) {
		return;
	}
	timer = wl_event_loop_add_timer(loop, paint, NULL);
	wl_event_loop_add_fd(loop, fd, WL_EVENT_READABLE, handle_change, NULL);
	read_state();
}

/* ---- labwc's own calls, on their way to wayland and wlroots -------------------------- */

__attribute__((visibility("default"))) struct wl_display *wl_display_create(void)
{
	struct wl_display *(*real)(void) = dlsym(RTLD_NEXT, "wl_display_create");
	struct wl_display *display = real();
	if (display && !loop) {
		loop = wl_display_get_event_loop(display);
	}
	return display;
}

static void note(struct wlr_scene_tree *tree, int width, int height, const float *colour,
		struct wlr_scene_rect *rect)
{
	if (making.count == 4 || making.tree != tree || making.colour != colour) {
		making.count = 0;
	}
	making.tree = tree;
	making.colour = colour;
	making.side[making.count++] = rect;
	if (making.count < 4) {
		return;
	}
	/* left and right alike, the bottom and the top as thick as they are wide; the focused
	 * window's colours are the ones shown as they are made */
	struct wlr_scene_rect **s = making.side;
	const int thick = s[0]->width;
	(void)width;
	if (thick <= 0 || s[1]->width != thick || s[2]->height != thick || height != thick
			|| s[0]->height != s[1]->height || !tree->node.enabled) {
		return;
	}
	struct border *b = calloc(1, sizeof(*b));
	if (!b) {
		return;
	}
	b->tree = tree;
	memcpy(b->side, s, sizeof(b->side));
	b->destroy.notify = handle_destroy;
	wl_signal_add(&tree->node.events.destroy, &b->destroy);
	wl_list_insert(&borders, &b->link);
}

__attribute__((visibility("default"))) struct wlr_scene_rect *wlr_scene_rect_create(
		struct wlr_scene_tree *parent, int width, int height, const float color[static 4])
{
	if (!make_rect) {
		make_rect = dlsym(RTLD_NEXT, "wlr_scene_rect_create");
		wl_list_init(&borders);
	}
	struct wlr_scene_rect *rect = make_rect(parent, width, height, color);
	if (rect && parent) {
		begin();
		note(parent, width, height, color, rect);
	}
	return rect;
}

/* what labwc starts must not get this too (what starts labwc hands it on) */
__attribute__((constructor)) static void leave_the_children_alone(void)
{
	if (dlsym(RTLD_DEFAULT, "wlr_scene_create")) {
		unsetenv("LD_PRELOAD");
	}
}
