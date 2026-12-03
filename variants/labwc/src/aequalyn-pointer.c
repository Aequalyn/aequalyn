/* aequalyn-pointer -- where the pointer is, for the shell's cursor effects
 * (Plume's trail, halo and shake to find) on niri and labwc. Hyprland tells
 * the shell itself, through its socket; these two have no such call.
 *
 * Prints "x y" (layout coordinates, the ones the screens use) on every move,
 * at most every few milliseconds:
 *
 *   - labwc (and any compositor with ext-image-copy-capture): the compositor
 *     itself reports the pointer, through a cursor capture session on every
 *     output. Exact.
 *   - niri (wlr-screencopy only): the pointer's motion, read through libinput
 *     as the compositor reads it (with the same acceleration, given on the
 *     command line), kept inside the screens as the compositor keeps it. When
 *     the pointer rests, a small screencopy around it with and without the
 *     cursor finds where it truly is, so it never drifts. Needs read access to
 *     /dev/input (the input group), as aequalyn-gestures does.
 *
 *   aequalyn-pointer [--mode auto|capture|motion] [--touchpad-accel S]
 *                    [--touchpad-profile adaptive|flat] [--mouse-accel S]
 *                    [--mouse-profile adaptive|flat] [--debug]
 *
 * Rebuild with build-aequalyn-pointer.sh.
 */
#define _GNU_SOURCE
#include <errno.h>
#include <fcntl.h>
#include <libinput.h>
#include <libudev.h>
#include <math.h>
#include <poll.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <time.h>
#include <unistd.h>
#include <wayland-client.h>

#include "ext-image-capture-source-v1-client.h"
#include "ext-image-copy-capture-v1-client.h"
#include "wlr-screencopy-unstable-v1-client.h"
#include "xdg-output-unstable-v1-client.h"

#define MAX_OUT 16
#define EMIT_MS 6          /* at most one line every 6 ms (about 160 a second) */
#define REST_MS 220        /* the pointer rests this long: look where it truly is */
#define NEAR 96            /* the region looked at around it, in each direction */

static bool debug;
static struct wl_display *dpy;
static struct wl_shm *shm;
static struct wl_seat *seat;
static struct wl_pointer *pointer;
static struct zxdg_output_manager_v1 *xdg_mgr;
static struct ext_output_image_capture_source_manager_v1 *src_mgr;
static struct ext_image_copy_capture_manager_v1 *copy_mgr;
static struct zwlr_screencopy_manager_v1 *sc_mgr;
static uint32_t sc_version;

struct out {
    uint32_t id;
    struct wl_output *wl;
    struct zxdg_output_v1 *xdg;
    struct ext_image_capture_source_v1 *src;
    struct ext_image_copy_capture_cursor_session_v1 *cur;
    int lx, ly, lw, lh;        /* logical place and size */
    int pw, ph;                /* the current mode, in pixels */
    int transform;
    bool inside;               /* the cursor is on this output (capture mode) */
};
static struct out outs[MAX_OUT];
static int nouts;

static double px = -1, py = -1;      /* where the pointer is */
static bool known;
static double last_x = -1e9, last_y = -1e9;
static long long last_emit, last_move;
static bool anchored = true, want_anchor;

static long long now_ms(void) {
    struct timespec t;
    clock_gettime(CLOCK_MONOTONIC, &t);
    return (long long)t.tv_sec * 1000 + t.tv_nsec / 1000000;
}

static void emit(bool force) {
    if (!known) return;
    long long t = now_ms();
    if (!force && t - last_emit < EMIT_MS) return;
    if (fabs(px - last_x) < 0.05 && fabs(py - last_y) < 0.05) return;
    last_x = px; last_y = py; last_emit = t;
    printf("%.1f %.1f\n", px, py);
    fflush(stdout);
}

/* ---- outputs ------------------------------------------------------------- */
static void out_geometry(void *d, struct wl_output *o, int32_t x, int32_t y, int32_t pw, int32_t ph,
                         int32_t sub, const char *make, const char *model, int32_t transform) {
    (void)o; (void)x; (void)y; (void)pw; (void)ph; (void)sub; (void)make; (void)model;
    ((struct out *)d)->transform = transform;
}
static void out_mode(void *d, struct wl_output *o, uint32_t flags, int32_t w, int32_t h, int32_t r) {
    (void)o; (void)r;
    if (flags & WL_OUTPUT_MODE_CURRENT) { ((struct out *)d)->pw = w; ((struct out *)d)->ph = h; }
}
static void out_done(void *d, struct wl_output *o) { (void)d; (void)o; }
static void out_scale(void *d, struct wl_output *o, int32_t s) { (void)d; (void)o; (void)s; }
static void out_name(void *d, struct wl_output *o, const char *n) { (void)d; (void)o; (void)n; }
static void out_desc(void *d, struct wl_output *o, const char *n) { (void)d; (void)o; (void)n; }
static const struct wl_output_listener out_listener = {
    .geometry = out_geometry, .mode = out_mode, .done = out_done, .scale = out_scale,
    .name = out_name, .description = out_desc,
};

static void xdg_pos(void *d, struct zxdg_output_v1 *x, int32_t lx, int32_t ly) {
    (void)x; ((struct out *)d)->lx = lx; ((struct out *)d)->ly = ly;
}
static void xdg_size(void *d, struct zxdg_output_v1 *x, int32_t w, int32_t h) {
    (void)x; ((struct out *)d)->lw = w; ((struct out *)d)->lh = h;
}
static void xdg_done(void *d, struct zxdg_output_v1 *x) { (void)d; (void)x; }
static void xdg_name(void *d, struct zxdg_output_v1 *x, const char *n) { (void)d; (void)x; (void)n; }
static void xdg_desc(void *d, struct zxdg_output_v1 *x, const char *n) { (void)d; (void)x; (void)n; }
static const struct zxdg_output_v1_listener xdg_listener = {
    .logical_position = xdg_pos, .logical_size = xdg_size, .done = xdg_done,
    .name = xdg_name, .description = xdg_desc,
};

/* the output's buffer size as the compositor shows it (a turned screen swaps them) */
static void buffer_size(const struct out *o, int *w, int *h) {
    bool turned = o->transform % 2 == 1;
    *w = turned ? o->ph : o->pw;
    *h = turned ? o->pw : o->ph;
}

static struct out *output_at(double x, double y) {
    for (int i = 0; i < nouts; i++) {
        struct out *o = &outs[i];
        if (o->lw > 0 && x >= o->lx && y >= o->ly && x < o->lx + o->lw && y < o->ly + o->lh) return o;
    }
    return NULL;
}

/* ---- capture mode: the compositor reports the cursor ------------------------ */
static void cur_enter(void *d, struct ext_image_copy_capture_cursor_session_v1 *c) {
    (void)c; ((struct out *)d)->inside = true;
}
static void cur_leave(void *d, struct ext_image_copy_capture_cursor_session_v1 *c) {
    (void)c; ((struct out *)d)->inside = false;
}
static void cur_position(void *d, struct ext_image_copy_capture_cursor_session_v1 *c, int32_t x, int32_t y) {
    (void)c;
    struct out *o = d;
    int bw, bh;
    buffer_size(o, &bw, &bh);
    if (bw <= 0 || bh <= 0 || o->lw <= 0 || o->lh <= 0) return;
    double nx = o->lx + (double)x * o->lw / bw, ny = o->ly + (double)y * o->lh / bh;
    /* a cursor partly on two screens is reported by both: the one it is on wins */
    if (nx < o->lx || ny < o->ly || nx >= o->lx + o->lw || ny >= o->ly + o->lh) return;
    px = nx; py = ny; known = true;
    emit(false);
}
static void cur_hotspot(void *d, struct ext_image_copy_capture_cursor_session_v1 *c, int32_t x, int32_t y) {
    (void)d; (void)c; (void)x; (void)y;
}
static const struct ext_image_copy_capture_cursor_session_v1_listener cur_listener = {
    .enter = cur_enter, .leave = cur_leave, .position = cur_position, .hotspot = cur_hotspot,
};

static void watch_cursor(struct out *o) {
    if (o->cur || !pointer || !src_mgr || !copy_mgr) return;
    o->src = ext_output_image_capture_source_manager_v1_create_source(src_mgr, o->wl);
    o->cur = ext_image_copy_capture_manager_v1_create_pointer_cursor_session(copy_mgr, o->src, pointer);
    ext_image_copy_capture_cursor_session_v1_add_listener(o->cur, &cur_listener, o);
}

/* ---- motion mode: libinput, as the compositor reads it ---------------------- */
static double tp_accel = 0, mouse_accel = 0;
static int tp_profile = -1, mouse_profile = -1;     /* -1: libinput's own */

static int open_restricted(const char *path, int flags, void *d) {
    (void)d;
    int fd = open(path, flags);
    return fd < 0 ? -errno : fd;
}
static void close_restricted(int fd, void *d) { (void)d; close(fd); }
static const struct libinput_interface li_iface = { open_restricted, close_restricted };

static int profile_of(const char *s) {
    if (!strcmp(s, "flat")) return LIBINPUT_CONFIG_ACCEL_PROFILE_FLAT;
    if (!strcmp(s, "adaptive")) return LIBINPUT_CONFIG_ACCEL_PROFILE_ADAPTIVE;
    return -1;
}

static void configure(struct libinput_device *dev) {
    if (!libinput_device_config_accel_is_available(dev)) return;
    bool touchpad = libinput_device_config_tap_get_finger_count(dev) > 0;
    double speed = touchpad ? tp_accel : mouse_accel;
    int profile = touchpad ? tp_profile : mouse_profile;
    if (profile >= 0) libinput_device_config_accel_set_profile(dev, profile);
    libinput_device_config_accel_set_speed(dev, speed < -1 ? -1 : speed > 1 ? 1 : speed);
}

/* niri: a move that would leave every screen stays on the one the pointer is on */
static void move_by(double dx, double dy) {
    if (nouts == 0) return;
    if (!known) {                       /* until the first look: the middle of the first screen */
        px = outs[0].lx + outs[0].lw / 2.0; py = outs[0].ly + outs[0].lh / 2.0; known = true;
    }
    struct out *here = output_at(px, py);
    double nx = px + dx, ny = py + dy;
    if (!output_at(nx, ny)) {
        if (!here) here = &outs[0];
        if (nx < here->lx) nx = here->lx;
        if (ny < here->ly) ny = here->ly;
        if (nx > here->lx + here->lw - 1) nx = here->lx + here->lw - 1;
        if (ny > here->ly + here->lh - 1) ny = here->ly + here->lh - 1;
    }
    px = nx; py = ny;
    last_move = now_ms();
    anchored = false;
    emit(false);
}

static void read_input(struct libinput *li) {
    libinput_dispatch(li);
    struct libinput_event *ev;
    while ((ev = libinput_get_event(li))) {
        enum libinput_event_type t = libinput_event_get_type(ev);
        if (t == LIBINPUT_EVENT_DEVICE_ADDED) {
            configure(libinput_event_get_device(ev));
        } else if (t == LIBINPUT_EVENT_POINTER_MOTION) {
            struct libinput_event_pointer *p = libinput_event_get_pointer_event(ev);
            move_by(libinput_event_pointer_get_dx(p), libinput_event_pointer_get_dy(p));
        }
        libinput_event_destroy(ev);
    }
}

/* ---- motion mode: finding the cursor with screencopy ------------------------- */
/* Three pictures of a region, without, with and again without the cursor. The cursor is
 * where the second differs from the other two while those two agree (what animates on its
 * own changes between them and is left out). */
struct shot {
    struct zwlr_screencopy_frame_v1 *frame;
    struct wl_buffer *buf;
    void *data;
    size_t size;
    uint32_t format, w, h, stride;
    bool got_buffer, invert, ready, failed, copied;
};

static int shm_file(size_t size) {
    int fd = memfd_create("aequalyn-pointer", MFD_CLOEXEC);
    if (fd < 0) return -1;
    if (ftruncate(fd, (off_t)size) < 0) { close(fd); return -1; }
    return fd;
}

static void shot_copy(struct shot *s) {
    if (s->copied || !s->got_buffer) return;
    s->size = (size_t)s->stride * s->h;
    int fd = shm_file(s->size);
    if (fd < 0) { s->failed = true; return; }
    s->data = mmap(NULL, s->size, PROT_READ | PROT_WRITE, MAP_SHARED, fd, 0);
    if (s->data == MAP_FAILED) { s->data = NULL; close(fd); s->failed = true; return; }
    struct wl_shm_pool *pool = wl_shm_create_pool(shm, fd, (int32_t)s->size);
    s->buf = wl_shm_pool_create_buffer(pool, 0, (int32_t)s->w, (int32_t)s->h, (int32_t)s->stride, s->format);
    wl_shm_pool_destroy(pool);
    close(fd);
    zwlr_screencopy_frame_v1_copy(s->frame, s->buf);
    s->copied = true;
}
static void sc_buffer(void *d, struct zwlr_screencopy_frame_v1 *f, uint32_t format, uint32_t w, uint32_t h, uint32_t stride) {
    (void)f;
    struct shot *s = d;
    if (s->got_buffer) return;
    s->format = format; s->w = w; s->h = h; s->stride = stride; s->got_buffer = true;
    if (sc_version < 3) shot_copy(s);
}
static void sc_flags(void *d, struct zwlr_screencopy_frame_v1 *f, uint32_t flags) {
    (void)f; ((struct shot *)d)->invert = flags & ZWLR_SCREENCOPY_FRAME_V1_FLAGS_Y_INVERT;
}
static void sc_ready(void *d, struct zwlr_screencopy_frame_v1 *f, uint32_t a, uint32_t b, uint32_t c) {
    (void)f; (void)a; (void)b; (void)c; ((struct shot *)d)->ready = true;
}
static void sc_failed(void *d, struct zwlr_screencopy_frame_v1 *f) { (void)f; ((struct shot *)d)->failed = true; }
static void sc_damage(void *d, struct zwlr_screencopy_frame_v1 *f, uint32_t x, uint32_t y, uint32_t w, uint32_t h) {
    (void)d; (void)f; (void)x; (void)y; (void)w; (void)h;
}
static void sc_dmabuf(void *d, struct zwlr_screencopy_frame_v1 *f, uint32_t a, uint32_t w, uint32_t h) {
    (void)d; (void)f; (void)a; (void)w; (void)h;
}
static void sc_buffer_done(void *d, struct zwlr_screencopy_frame_v1 *f) { (void)f; shot_copy(d); }
static const struct zwlr_screencopy_frame_v1_listener sc_listener = {
    .buffer = sc_buffer, .flags = sc_flags, .ready = sc_ready, .failed = sc_failed,
    .damage = sc_damage, .linux_dmabuf = sc_dmabuf, .buffer_done = sc_buffer_done,
};

static void shot_free(struct shot *s) {
    if (s->frame) zwlr_screencopy_frame_v1_destroy(s->frame);
    if (s->buf) wl_buffer_destroy(s->buf);
    if (s->data) munmap(s->data, s->size);
    memset(s, 0, sizeof *s);
}

/* w < 0: the whole output */
static bool take(struct shot *s, struct out *o, int cursor, int x, int y, int w, int h) {
    memset(s, 0, sizeof *s);
    s->frame = w < 0 ? zwlr_screencopy_manager_v1_capture_output(sc_mgr, cursor, o->wl)
                     : zwlr_screencopy_manager_v1_capture_output_region(sc_mgr, cursor, o->wl, x, y, w, h);
    zwlr_screencopy_frame_v1_add_listener(s->frame, &sc_listener, s);
    long long until = now_ms() + 1000;
    while (!s->ready && !s->failed && now_ms() < until)
        if (wl_display_dispatch(dpy) < 0) return false;
    return s->ready && s->data && (s->format == WL_SHM_FORMAT_XRGB8888 || s->format == WL_SHM_FORMAT_ARGB8888
                                   || s->format == WL_SHM_FORMAT_XBGR8888 || s->format == WL_SHM_FORMAT_ABGR8888);
}

/* A box in a screencopy buffer (w x h, the output's own orientation) to where it shows,
 * through the output's transform (as wlroots' wlr_box_transform does). */
static void transform_box(int t, int w, int h, int *x0, int *y0, int *x1, int *y1) {
    int ax = *x0, ay = *y0, bw = *x1 - *x0 + 1, bh = *y1 - *y0 + 1, nx, ny;
    switch (t) {
    case WL_OUTPUT_TRANSFORM_90:          nx = h - ay - bh; ny = ax;          break;
    case WL_OUTPUT_TRANSFORM_180:         nx = w - ax - bw; ny = h - ay - bh; break;
    case WL_OUTPUT_TRANSFORM_270:         nx = ay;          ny = w - ax - bw; break;
    case WL_OUTPUT_TRANSFORM_FLIPPED:     nx = w - ax - bw; ny = ay;          break;
    case WL_OUTPUT_TRANSFORM_FLIPPED_90:  nx = ay;          ny = ax;          break;
    case WL_OUTPUT_TRANSFORM_FLIPPED_180: nx = ax;          ny = h - ay - bh; break;
    case WL_OUTPUT_TRANSFORM_FLIPPED_270: nx = h - ay - bh; ny = w - ax - bw; break;
    default:                              nx = ax;          ny = ay;          break;
    }
    if (t % 2 == 1) { int tmp = bw; bw = bh; bh = tmp; }
    *x0 = nx; *y0 = ny; *x1 = nx + bw - 1; *y1 = ny + bh - 1;
}

/* looks in a region of an output (output-local logical coordinates); true when found */
static bool look(struct out *o, int x, int y, int w, int h) {
    if (w <= 0 || h <= 0) return false;
    struct shot a, b, c;
    bool ok = take(&a, o, 0, x, y, w, h) && take(&b, o, 1, x, y, w, h) && take(&c, o, 0, x, y, w, h)
              && a.w == b.w && a.w == c.w && a.h == b.h && a.h == c.h && a.stride == b.stride && a.stride == c.stride;
    int x0 = 1 << 30, y0 = 1 << 30, x1 = -1, y1 = -1;
    if (ok) {
        for (uint32_t r = 0; r < a.h; r++) {
            const uint32_t *pa = (const uint32_t *)((const char *)a.data + (size_t)r * a.stride);
            const uint32_t *pb = (const uint32_t *)((const char *)b.data + (size_t)r * b.stride);
            const uint32_t *pc = (const uint32_t *)((const char *)c.data + (size_t)r * c.stride);
            for (uint32_t col = 0; col < a.w; col++) {
                uint32_t va = pa[col] & 0xffffff, vb = pb[col] & 0xffffff, vc = pc[col] & 0xffffff;
                if (va == vc && va != vb) {
                    int row = a.invert ? (int)(a.h - 1 - r) : (int)r;
                    if ((int)col < x0) x0 = (int)col;
                    if ((int)col > x1) x1 = (int)col;
                    if (row < y0) y0 = row;
                    if (row > y1) y1 = row;
                }
            }
        }
    }
    int bw = (int)a.w, bh = (int)a.h;
    shot_free(&a); shot_free(&b); shot_free(&c);
    if (!ok || x1 < 0) return false;
    transform_box(o->transform, bw, bh, &x0, &y0, &x1, &y1);
    if (o->transform % 2 == 1) { int tmp = bw; bw = bh; bh = tmp; }
    double sx = (double)w / bw, sy = (double)h / bh;
    /* a cursor is small: anything bigger is something else changing */
    if ((x1 - x0) * sx > 160 || (y1 - y0) * sy > 160) return false;
    double bx0 = o->lx + x + x0 * sx, by0 = o->ly + y + y0 * sy;
    double bx1 = o->lx + x + (x1 + 1) * sx, by1 = o->ly + y + (y1 + 1) * sy;
    /* inside the cursor's picture already: it is right (the hotspot is somewhere in it) */
    if (known && px >= bx0 - 2 && px <= bx1 + 2 && py >= by0 - 2 && py <= by1 + 2) return true;
    /* an arrow points from its top left corner, where most hotspots are */
    px = bx0; py = by0; known = true;
    if (debug) fprintf(stderr, "found at %.0f,%.0f (%.0fx%.0f)\n", bx0, by0, bx1 - bx0, by1 - by0);
    return true;
}

static void anchor(void) {
    if (!sc_mgr || !shm || nouts == 0) return;
    anchored = true;
    struct out *o = known ? output_at(px, py) : NULL;
    if (o) {
        int x = (int)px - o->lx - NEAR, y = (int)py - o->ly - NEAR, w = 2 * NEAR, h = 2 * NEAR;
        if (x < 0) { w += x; x = 0; }
        if (y < 0) { h += y; y = 0; }
        if (x + w > o->lw) w = o->lw - x;
        if (y + h > o->lh) h = o->lh - y;
        if (look(o, x, y, w, h)) { emit(true); return; }
    }
    /* lost (or never known): every screen, the one it should be on first */
    for (int pass = 0; pass < 2; pass++)
        for (int i = 0; i < nouts; i++) {
            if ((pass == 0) != (&outs[i] == o)) continue;
            if (look(&outs[i], 0, 0, outs[i].lw, outs[i].lh)) { emit(true); return; }
        }
}

/* ---- registry --------------------------------------------------------------- */
static void seat_caps(void *d, struct wl_seat *s, uint32_t caps) {
    (void)d;
    if ((caps & WL_SEAT_CAPABILITY_POINTER) && !pointer) {
        pointer = wl_seat_get_pointer(s);
        for (int i = 0; i < nouts; i++) watch_cursor(&outs[i]);
    }
}
static void seat_name(void *d, struct wl_seat *s, const char *n) { (void)d; (void)s; (void)n; }
static const struct wl_seat_listener seat_listener = { seat_caps, seat_name };

static void add_output(struct wl_registry *r, uint32_t id, uint32_t v) {
    if (nouts >= MAX_OUT) return;
    struct out *o = &outs[nouts++];
    memset(o, 0, sizeof *o);
    o->id = id;
    o->wl = wl_registry_bind(r, id, &wl_output_interface, v < 4 ? v : 4);
    wl_output_add_listener(o->wl, &out_listener, o);
    if (xdg_mgr) {
        o->xdg = zxdg_output_manager_v1_get_xdg_output(xdg_mgr, o->wl);
        zxdg_output_v1_add_listener(o->xdg, &xdg_listener, o);
    }
    watch_cursor(o);
}

static uint32_t pending_outputs[MAX_OUT][2];
static int npending;

static void reg_global(void *d, struct wl_registry *r, uint32_t id, const char *iface, uint32_t v) {
    (void)d;
    if (!strcmp(iface, wl_shm_interface.name)) shm = wl_registry_bind(r, id, &wl_shm_interface, 1);
    else if (!strcmp(iface, wl_seat_interface.name) && !seat) {
        seat = wl_registry_bind(r, id, &wl_seat_interface, v < 5 ? v : 5);
        wl_seat_add_listener(seat, &seat_listener, NULL);
    } else if (!strcmp(iface, zxdg_output_manager_v1_interface.name))
        xdg_mgr = wl_registry_bind(r, id, &zxdg_output_manager_v1_interface, v < 3 ? v : 3);
    else if (!strcmp(iface, ext_output_image_capture_source_manager_v1_interface.name))
        src_mgr = wl_registry_bind(r, id, &ext_output_image_capture_source_manager_v1_interface, 1);
    else if (!strcmp(iface, ext_image_copy_capture_manager_v1_interface.name))
        copy_mgr = wl_registry_bind(r, id, &ext_image_copy_capture_manager_v1_interface, 1);
    else if (!strcmp(iface, zwlr_screencopy_manager_v1_interface.name)) {
        sc_version = v < 3 ? v : 3;
        sc_mgr = wl_registry_bind(r, id, &zwlr_screencopy_manager_v1_interface, sc_version);
    } else if (!strcmp(iface, wl_output_interface.name)) {
        /* bound once the managers are known (they may come later in the list) */
        if (xdg_mgr || npending >= MAX_OUT) add_output(r, id, v);
        else { pending_outputs[npending][0] = id; pending_outputs[npending][1] = v; npending++; }
    }
}
static void reg_remove(void *d, struct wl_registry *r, uint32_t id) {
    (void)d; (void)r;
    for (int i = 0; i < nouts; i++) {
        if (outs[i].id != id) continue;
        struct out *o = &outs[i];
        if (o->cur) ext_image_copy_capture_cursor_session_v1_destroy(o->cur);
        if (o->src) ext_image_capture_source_v1_destroy(o->src);
        if (o->xdg) zxdg_output_v1_destroy(o->xdg);
        wl_output_release(o->wl);
        outs[i] = outs[--nouts];
        /* the screen it was on is gone: look again */
        if (known && !output_at(px, py)) want_anchor = true;
        return;
    }
}
static const struct wl_registry_listener reg_listener = { reg_global, reg_remove };

int main(int argc, char **argv) {
    const char *mode = "auto";
    for (int i = 1; i < argc; i++) {
        const char *a = argv[i], *v = i + 1 < argc ? argv[i + 1] : "";
        if (!strcmp(a, "--debug")) debug = true;
        else if (!strcmp(a, "--mode")) { mode = v; i++; }
        else if (!strcmp(a, "--touchpad-accel")) { tp_accel = atof(v); i++; }
        else if (!strcmp(a, "--mouse-accel")) { mouse_accel = atof(v); i++; }
        else if (!strcmp(a, "--touchpad-profile")) { tp_profile = profile_of(v); i++; }
        else if (!strcmp(a, "--mouse-profile")) { mouse_profile = profile_of(v); i++; }
        else if (!strcmp(a, "-h") || !strcmp(a, "--help")) {
            puts("usage: aequalyn-pointer [--mode auto|capture|motion] [--touchpad-accel S] [--touchpad-profile P]\n"
                 "                        [--mouse-accel S] [--mouse-profile P] [--debug]");
            return 0;
        } else { fprintf(stderr, "aequalyn-pointer: unknown argument %s\n", a); return 2; }
    }

    dpy = wl_display_connect(NULL);
    if (!dpy) { fprintf(stderr, "aequalyn-pointer: no Wayland display\n"); return 1; }
    struct wl_registry *reg = wl_display_get_registry(dpy);
    wl_registry_add_listener(reg, &reg_listener, NULL);
    wl_display_roundtrip(dpy);
    for (int i = 0; i < npending; i++) add_output(reg, pending_outputs[i][0], pending_outputs[i][1]);
    npending = 0;
    wl_display_roundtrip(dpy);
    wl_display_roundtrip(dpy);

    bool capture = src_mgr && copy_mgr && strcmp(mode, "motion") != 0;
    if (!capture && !strcmp(mode, "capture")) {
        fprintf(stderr, "aequalyn-pointer: this compositor has no cursor capture\n");
        return 1;
    }
    if (!capture && (!xdg_mgr || !shm)) {
        fprintf(stderr, "aequalyn-pointer: this compositor reports neither the cursor nor the screens\n");
        return 1;
    }

    struct udev *udev = NULL;
    struct libinput *li = NULL;
    if (!capture) {
        udev = udev_new();
        li = udev ? libinput_udev_create_context(&li_iface, NULL, udev) : NULL;
        if (!li || libinput_udev_assign_seat(li, "seat0") != 0) {
            fprintf(stderr, "aequalyn-pointer: cannot read the input devices (is the user in the input group?)\n");
            return 1;
        }
        read_input(li);
        want_anchor = true;
    }
    if (debug) fprintf(stderr, "aequalyn-pointer: %s, %d outputs\n", capture ? "capture" : "motion", nouts);

    struct pollfd fds[2] = {
        { .fd = wl_display_get_fd(dpy), .events = POLLIN },
        { .fd = li ? libinput_get_fd(li) : -1, .events = POLLIN },
    };
    for (;;) {
        while (wl_display_prepare_read(dpy) != 0)
            if (wl_display_dispatch_pending(dpy) < 0) return 1;
        if (wl_display_flush(dpy) < 0 && errno != EAGAIN) { wl_display_cancel_read(dpy); return 1; }

        int timeout = -1;
        long long t = now_ms();
        if (known && (fabs(px - last_x) >= 0.05 || fabs(py - last_y) >= 0.05))
            timeout = (int)(EMIT_MS - (t - last_emit) > 0 ? EMIT_MS - (t - last_emit) : 0);
        if (li && (!anchored || want_anchor)) {
            int rest = want_anchor ? 0 : (int)(REST_MS - (t - last_move) > 0 ? REST_MS - (t - last_move) : 0);
            if (timeout < 0 || rest < timeout) timeout = rest;
        }

        int n = poll(fds, li ? 2 : 1, timeout);
        if (n < 0 && errno != EINTR) { wl_display_cancel_read(dpy); return 1; }
        if (n > 0 && (fds[0].revents & POLLIN)) {
            if (wl_display_read_events(dpy) < 0) return 1;
        } else {
            wl_display_cancel_read(dpy);
        }
        if (fds[0].revents & (POLLERR | POLLHUP)) return 1;
        if (wl_display_dispatch_pending(dpy) < 0) return 1;
        if (li && n > 0 && (fds[1].revents & POLLIN)) read_input(li);

        emit(false);
        if (li && (want_anchor || (!anchored && now_ms() - last_move >= REST_MS))) {
            want_anchor = false;
            anchor();
        }
    }
}
