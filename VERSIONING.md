# Versioning

A version marks a **publish**: an update people get through `aequalyn-update`, or an ISO. It
is not given to every commit. Aequalyn has one version for all of its repositories
(aequalyn, aequalyn-shell, aequalyn-installer, aequalyn-site, aequalyn-iso, aequalyn-pkgs,
aequalyn-themes, aequalyn-market, aequalyn-lockscreens (retired, tagged so that older installs
can still update), .github): they ship together, so
their commits are read as one timeline, and a publish holds every commit made in any of them
since the publish before it.

    A.B.C.D-N

| Part | Name | Moves when | Resets |
|------|------|------------|--------|
| A | generation | decided: a change existing installs cannot migrate across (1 = first stable) | B, C, D, N |
| B | release line | decided: a milestone, with release notes and a new ISO (0.1.0.0 is the first) | C, D, N |
| C | features | the publish holds at least one `feat` commit | D, N |
| D | bug fixes | the publish holds no `feat`, and at least one `fix` or `perf` | N |
| -N | small | the publish holds only `style`, `docs`, `build`, `chore`, `refactor`, `test`, `ci` | — |

`-N` is written only when it is above 0: `0.1.2.0`, `0.1.2.1`, `0.1.2.1-1`.

Between publishes, a build is the last version and the commits made since it, `0.1.2.1+4`
(four commits after 0.1.2.1): it tells exactly what is running without being a version.

## What goes where

The commit's type alone decides; nothing is judged afterwards. Commits stay one sentence,
`type(scope): what changed`.

- **feat**: something new a person can use or see.
- **fix / perf**: a real bug: a crash, wrong behaviour, a setting that does not apply, a
  slowdown.
- **style**: a small visible correction: wording, a translation, spacing, a colour,
  alignment.
- **build**: a rebuild or dependency update with nothing changed of its own (after a
  Quickshell or Qt update, a package bump).
- **docs, chore, refactor, test, ci**: upkeep that changes nothing a person meets.

## Example

    0.0.136.1    the history: every commit until the first publish is a 0.0.x version
    0.1.0.0      the first release: the code as it is then, nothing new needed
    0.1.0.0+7    seven commits later, not yet published
    0.1.1.0      published: they held a feature
    0.1.1.1      published: only bug fixes since 0.1.1.0
    0.1.1.1-1    published: only a translation corrected and a rebuild after a Quickshell update
    0.1.2.0      published: a new feature again
    0.2.0.0      the next release line, decided

## Publishing

    scripts/version.py                 this build (0.1.1.1+3)
    scripts/version.py next            the version a publish now would be
    scripts/version.py changelog       CHANGELOG.md as it would be
    scripts/version.py publish         write CHANGELOG.md and VERSION
    scripts/version.py publish 0.2.0.0 the same, starting a new release line

After `publish`, commit the two files (`docs(release): publish Aequalyn A.B.C.D`) and push
every repository, then run `scripts/version.py tag --push`: it puts `vA.B.C.D` on the head
of every repository at once, and refuses (tagging nothing) while one has uncommitted
changes, is not what origin has, or already has that tag. The tag in this repository is
what the script reads back.

## Releases

A release is a version people on stable get, with an ISO. Every `A.B.0.0` is one, always.
Any other version (`A.B.C.0`, `A.B.C.D`, `A.B.0.0-N`, `A.B.C.0-N`) is one only when you make
it one, when stable needs it (a fix that cannot wait for the next release line, an ISO):

    scripts/version.py release 0.1.2.0 --push

That marks the published version `released/v0.1.2.0` beside its tag in this repository; it
refuses a version that is not tagged yet, and has nothing to do for an `A.B.0.0`.

Its ISO is built from the tagged repositories and put on GitHub by `aequalyn-iso`'s
`bin/aequalyn-iso-publish`, one release per version. aequalyn.com takes the newest from there
and offers it as one file, <https://aequalyn.com/iso/latest>; GitHub keeps them all.

## Channels

`aequalyn-update` gets one of two channels, `updateChannel` in your settings.json (System →
Updates in the Control Center, or `aequalyn-update --channel stable|edge`):

- **stable** (the default), for everyone: the newest release, its tag on every repository.
  It never mixes in `main`: if a repository it updates lacks the tag, it stops before
  changing anything. Before the first release (0.1.0.0) it was `main`, like edge.
- **edge**, for development: `main` of every repository, every commit as soon as it is
  pushed, released or not, bugs included: a build between two versions, `0.1.2.1+4`.

You can switch either way at any time:

- **stable to edge**: your settings (`~/.config/aequalyn`) and the record of the migrations
  that ran are saved first, in `~/.local/state/aequalyn/pre-edge`, then every repository
  moves to `main`.
- **edge back to stable**: every repository returns to the newest release, and your settings
  and the migration record go back to how they were when you left stable, so nothing from
  your time on edge stays; the settings you had on edge are kept in
  `~/.local/state/aequalyn/backups/edge-settings-*`, just in case. What an edge migration
  changed outside your settings is not undone.

The switch is seen on the next update (the channel last applied is in
`~/.local/state/aequalyn/channel`). The Control Center's About page shows the version
installed and the channel.

## History

Until the first publish nothing is tagged, so every commit made before it is read as the
versions it would have shipped as, the way a feature release, its patch releases and a revision follow each other:

- a run of `feat` commits is one feature version (C);
- a run of `fix` / `perf` commits after it is one bug-fix version (D);
- a run of small commits is one small version (-N);
- one or two fixes or small changes in the middle of feature work ship with that feature
  version, and one or two small changes inside or right after bug-fix work ship with it;
  three or more in a row are a version of their own;
- no version spans a pause of more than three hours between two commits: the work was pushed
  in between, so it was a separate update.

The history keeps going on its own: each new commit gets its 0.0.x version until you publish
the first release with `scripts/version.py publish 0.1.0.0`. That starts the 0.1 line and
may hold nothing new: it marks the code as it is then. Everything before it stays the 0.0.x
version it was; from there on a version is a publish (above).

Commits from before the conventional types, or whose type is a scope (`labwc:`,
`install:`), are read with `scripts/version-history.tsv` (features and bug fixes by what they
did); any other such commit counts as small. Merge commits do not count.
