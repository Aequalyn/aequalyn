# Versioning

A version marks a **publish**: an update people get through `aequalyn-update`, or an ISO. It
is not given to every commit. Aequalyn has one version for all of its repositories
(aequalyn, aequalyn-shell, aequalyn-installer, aequalyn-site, aequalyn-iso, aequalyn-pkgs,
aequalyn-themes, aequalyn-market, aequalyn-lockscreens, .github): they ship together, so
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

    0.1.0.0      the first release: everything until then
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

After `publish`, commit the two files (`docs(release): publish Aequalyn A.B.C.D`), tag that
commit `vA.B.C.D` in this repository and the same name on each repository's head, and push
the tags. The tag in this repository is what the script reads back.

## Channels

`aequalyn-update` gets one of two channels, `updateChannel` in your settings.json (System →
Updates in the Control Center, or `aequalyn-update --channel stable|edge`):

- **stable** (the default): the newest published version, the tag `vA.B.C.D[-N]` on every
  repository. Until the first version is published it is `main`, like edge.
- **edge**: `main` of every repository, every change as soon as it is pushed: a build
  between two versions, `0.1.2.1+4`.

The Control Center's About page shows the version installed and the channel.

## History

Before 0.1.0.0 nothing was tagged, so the history is read as the versions it would have
shipped as, the way a feature release, its patch releases and a revision follow each other:

- a run of `feat` commits is one feature version (C);
- a run of `fix` / `perf` commits after it is one bug-fix version (D);
- a run of small commits is one small version (-N);
- one or two fixes or small changes in the middle of feature work ship with that feature
  version, and one or two small changes inside or right after bug-fix work ship with it;
  three or more in a row are a version of their own;
- no version spans a pause of more than three hours between two commits: the work was pushed
  in between, so it was a separate update.

That gives `0.0.1.0` to `0.0.133.0`. The latest batch belongs to 0.1.0.0, the first
release, which starts the 0.1 line; from there on a version is a publish (above).

Commits from before the conventional types, or whose type is a scope (`labwc:`,
`install:`), are read with `scripts/version-history.tsv` (features and bug fixes by what they
did); any other such commit counts as small. Merge commits do not count.
