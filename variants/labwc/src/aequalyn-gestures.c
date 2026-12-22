/* aequalyn-gestures -- 3-finger swipe to switch labwc workspaces, in sync with
 * the bar. labwc 0.20.3 does NOT bind swipe to its own actions in rc.xml, and
 * Wayland pointer-gestures are only sent to the client owning the focused
 * surface (a surface-less helper receives nothing). This client reads touchpad
 * events directly via libinput (same mechanism libinput-gestures uses), and on
 * a horizontal 3-finger swipe invokes `aequalyn-labwc-workspace next|prev`,
 * which switches workspace through the shell IPC (updating LabwcService so the
 * bar's active pill follows).
 *
 * Horizontal 3-finger swipe: swipe LEFT -> next workspace, RIGHT -> previous.
 * Set AEQUALYN_GESTURES_INVERT=1 to swap. AEQUALYN_GESTURES_DEBUG=1 logs.
 * Requires read access to /dev/input (add user to `input` group) + libinput/libudev.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <errno.h>
#include <fcntl.h>
#include <unistd.h>
#include <sys/wait.h>
#include <sys/select.h>
#include <libinput.h>
#include <libudev.h>

#define TARGET_FINGERS 3
#define SWIPE_THRESHOLD 40.0

static int invert = 0;
static int debug = 0;
static int swipe_fingers = 0;
static double accum_x = 0.0;
static double accum_y = 0.0;

static void spawn_workspace(const char *direction) {
    pid_t pid = fork();
    if (pid == 0) {
        execlp("aequalyn-labwc-workspace", "aequalyn-labwc-workspace", direction, (char *)NULL);
        _exit(127);
    } else if (pid > 0) {
        int status;
        (void)waitpid(pid, &status, WNOHANG);
    }
}

static int open_restricted(const char *path, int flags, void *data) {
    (void)data;
    int fd = open(path, flags);
    if (fd < 0) fprintf(stderr, "aequalyn-gestures: cannot open %s: %s\n", path, strerror(errno));
    return fd < 0 ? -errno : fd;
}

static void close_restricted(int fd, void *data) {
    (void)data;
    close(fd);
}

static const struct libinput_interface interface = {
    .open_restricted = open_restricted,
    .close_restricted = close_restricted,
};

int main(int argc, char **argv) {
    for (int i = 1; i < argc; i++) {
        if (!strcmp(argv[i], "-h") || !strcmp(argv[i], "--help")) {
            puts("usage: aequalyn-gestures [--help]\n"
                 "A daemon with no options: a horizontal 3-finger swipe calls\n"
                 "aequalyn-labwc-workspace next|prev. AEQUALYN_GESTURES_INVERT=1 swaps\n"
                 "the direction, AEQUALYN_GESTURES_DEBUG=1 logs swipes. Requires read\n"
                 "access to /dev/input (the `input` group) via libinput/libudev.");
            return 0;
        }
    }

    invert = getenv("AEQUALYN_GESTURES_INVERT") != NULL;
    debug = getenv("AEQUALYN_GESTURES_DEBUG") != NULL;

    struct udev *udev = udev_new();
    if (!udev) { fprintf(stderr, "aequalyn-gestures: udev_new failed\n"); return 1; }

    struct libinput *li = libinput_udev_create_context(&interface, NULL, udev);
    if (!li) { fprintf(stderr, "aequalyn-gestures: libinput_udev_create_context failed\n"); return 1; }
    if (libinput_udev_assign_seat(li, "seat0") != 0) {
        fprintf(stderr, "aequalyn-gestures: libinput_udev_assign_seat failed\n");
        return 1;
    }

    int fd = libinput_get_fd(li);
    /* drain initial device-added events */
    libinput_dispatch(li);
    while (libinput_get_event(li)) { /* discard */ }

    for (;;) {
        /* block until input is ready */
        fd_set rfds; FD_ZERO(&rfds); FD_SET(fd, &rfds);
        int r = select(fd + 1, &rfds, NULL, NULL, NULL);
        if (r < 0) { if (errno == EINTR) continue; break; }
        if (libinput_dispatch(li) != 0) { /* keep going */ }

        struct libinput_event *event;
        while ((event = libinput_get_event(li)) != NULL) {
            enum libinput_event_type type = libinput_event_get_type(event);
            /* libinput_event_get_gesture_event is only valid on gesture events */
            if (type == LIBINPUT_EVENT_GESTURE_SWIPE_BEGIN) {
                struct libinput_event_gesture *g = libinput_event_get_gesture_event(event);
                swipe_fingers = libinput_event_gesture_get_finger_count(g);
                accum_x = 0.0; accum_y = 0.0;
                if (debug) fprintf(stderr, "aequalyn-gestures: swipe begin fingers=%d\n", swipe_fingers);
            } else if (type == LIBINPUT_EVENT_GESTURE_SWIPE_UPDATE) {
                struct libinput_event_gesture *g = libinput_event_get_gesture_event(event);
                if (swipe_fingers == TARGET_FINGERS) {
                    accum_x += libinput_event_gesture_get_dx(g);
                    accum_y += libinput_event_gesture_get_dy(g);
                }
            } else if (type == LIBINPUT_EVENT_GESTURE_SWIPE_END) {
                struct libinput_event_gesture *g = libinput_event_get_gesture_event(event);
                int cancelled = libinput_event_gesture_get_cancelled(g);
                if (swipe_fingers == TARGET_FINGERS && !cancelled) {
                    double ax = accum_x < 0 ? -accum_x : accum_x;
                    double ay = accum_y < 0 ? -accum_y : accum_y;
                    if (debug) fprintf(stderr, "aequalyn-gestures: swipe end dx=%.1f dy=%.1f\n", accum_x, accum_y);
                    if (ax > ay && ax >= SWIPE_THRESHOLD) {
                        int go_next = accum_x < 0;   /* swipe left -> next */
                        if (invert) go_next = !go_next;
                        spawn_workspace(go_next ? "next" : "prev");
                    }
                }
                swipe_fingers = 0; accum_x = 0.0; accum_y = 0.0;
            }

            libinput_event_destroy(event);
        }
    }

    return 0;
}
