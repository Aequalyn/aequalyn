#!/usr/bin/env python3
"""scripts/version.py -- Aequalyn's version, A.B.C.D-N, one per published update.

The rules are in VERSIONING.md. A version marks a publish (what aequalyn-update and the ISO
deliver), not a commit. All of Aequalyn's repositories are read as one timeline; a publish is
the tag vA.B.C.D[-N] on a commit of this repository, and it holds every commit, in any
repository, made since the publish before it. What it holds sets the next version:

    any feat                                      C + 1   (D and N back to 0)
    else any fix or perf                          D + 1   (N back to 0)
    else only style, docs, build, chore, ...      N + 1   (shown as -N)

Until the first publish there are no tags: the history, every commit before the first
published version's commit, is read as the versions it would have shipped as. A run of commits of one kind is one 0.0.x
version (features, then their bug fixes, then small changes), one or two fixes or small
changes inside feature work ship with it, and no version spans a pause of more than three
hours. These are reconstructed, not releases people received.

A and B are decided, not counted (`publish A.B.0.0`). Between publishes a build is the last
version and the commits since it: 0.1.3.1+4. Commits from before the conventional types are
read with scripts/version-history.tsv; any other one counts as small. Merges do not count.

The repositories are the ones checked out beside this one (../aequalyn-shell, ...), or given
with --repo name=path. Every one must be there: a version counted without one would be wrong.

    scripts/version.py                 this build: the last version, +commits since it
    scripts/version.py next            the version the commits since the last publish make
    scripts/version.py changelog       print CHANGELOG.md as it is after publishing them
    scripts/version.py write           write CHANGELOG.md (the commits since the last version
                                       under Unreleased) and VERSION, publishing nothing
    scripts/version.py publish [A.B.0.0]
                                       write CHANGELOG.md and VERSION for that publish (A.B.0.0
                                       to start a new release line); commit them, then tag the
                                       commit vVERSION in every repository
    scripts/version.py tag [--push]    tag the head of every repository vVERSION (VERSION as
                                       published and committed), after checking each is clean,
                                       pushed and without that tag; --push sends the tags
    scripts/version.py release [A.B.C.D[-N]] [--push]
                                       mark a published version released (released/vA.B.C.D-N
                                       beside its tag), so the stable channel gets it: for an
                                       ISO of a version that is not A.B.0.0, which always is
"""
import argparse, collections, datetime, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
# short name -> directory name beside this one
REPOS = {"core": "aequalyn", "shell": "aequalyn-shell", "installer": "aequalyn-installer",
         "site": "aequalyn-site", "iso": "aequalyn-iso", "pkgs": "aequalyn-pkgs",
         "themes": "aequalyn-themes", "market": "aequalyn-market",
         "lockscreens": "aequalyn-lockscreens", "github": ".github"}
FEATURE, BUG = {"feat"}, {"fix", "perf"}
SMALL = {"style", "docs", "build", "chore", "refactor", "test", "ci", "revert"}
SUBJECT = re.compile(r"^(?P<type>[a-z]+)(?:\((?P<scope>[^)]*)\))?!?:\s*(?P<text>.+)$")
TAG = re.compile(r"^v(\d+)\.(\d+)\.(\d+)\.(\d+)(?:-(\d+))?$")
GROUPS = [("C", "Features"), ("D", "Bug fixes"), ("N", "Small changes")]
# before the first publish there were no tags: the history is read as the versions it would
# have shipped as (batches()); a version never spans a pause longer than PAUSE, and a run of
# fewer than SPRINKLE fixes or small changes ships with the work around it
PAUSE = 3 * 3600
SPRINKLE = 3
# the reconstructed history runs until the first publish: every commit made before the
# first published version's commit is a 0.0.x version, so it keeps going on its own until
# then, and is never read differently afterwards (later commits wait for a publish)


def fmt(v):
    a, b, c, d, n = v
    return f"{a}.{b}.{c}.{d}" + (f"-{n}" if n else "")


def parse(text):
    m = TAG.match("v" + text.lstrip("v"))
    if not m:
        sys.exit(f"not a version: {text} (A.B.C.D or A.B.C.D-N)")
    return tuple(int(x or 0) for x in m.groups())


def git(path, *args):
    return subprocess.run(["git", "-C", str(path), *args], capture_output=True, text=True).stdout


def history_table():
    table = {}
    for line in (ROOT / "scripts" / "version-history.tsv").read_text().splitlines():
        if line.strip() and not line.startswith("#"):
            repo, commit, part = line.split("\t")[:3]
            table[(repo, commit)] = part
    return table


def part_of(name, full, subject, table):
    m = SUBJECT.match(subject)
    kind = m.group("type") if m else ""
    if kind in FEATURE:
        return "C"
    if kind in BUG:
        return "D"
    if kind in SMALL:
        return "N"
    return table.get((name, full[:7]), "N")


def read_commits(paths):
    table, rows = history_table(), []
    for name, path in paths.items():
        for line in git(path, "log", "--no-merges", "--format=%at%x09%H%x09%s").splitlines():
            at, full, subject = line.split("\t", 2)
            rows.append({"at": int(at), "repo": name, "commit": full, "subject": subject,
                         "part": part_of(name, full, subject, table)})
    # one timeline: by the time each was made; the repositories' order breaks a tie
    order = list(REPOS)
    rows.sort(key=lambda r: (r["at"], order.index(r["repo"])))
    return rows


def publishes():
    """the publishes so far, oldest first: (version, time of the tagged commit)"""
    out = []
    for tag in git(ROOT, "tag", "--list", "v*").split():
        if TAG.match(tag):
            at = git(ROOT, "log", "-1", "--format=%at", tag).strip()
            out.append((parse(tag), int(at)))
    return sorted(out, key=lambda p: p[1])


def step(v, parts):
    a, b, c, d, n = v
    if "C" in parts:
        return (a, b, c + 1, 0, 0)
    if "D" in parts:
        return (a, b, c, d + 1, 0)
    return (a, b, c, d, n + 1)


def batches(rows):
    """the history before the first publish, as the versions it would have shipped as: a run of
    commits of one kind is one version (features, bug fixes, small changes), as a feature
    release, then its patch releases, then a revision would; one or two fixes or small changes
    in the middle of feature work ship with it, and one or two small changes after a run of
    fixes ship with them; a pause of more than PAUSE between two commits always ends a version"""
    runs = []
    for r in rows:
        if runs and runs[-1][0] == r["part"] and r["at"] - runs[-1][1][-1]["at"] <= PAUSE:
            runs[-1][1].append(r)
        else:
            runs.append([r["part"], [r]])

    def close(a, b):
        return b[1][0]["at"] - a[1][-1]["at"] <= PAUSE

    merged = True
    while merged:
        merged = False
        for i in range(1, len(runs) - 1):
            prev, cur, nxt = runs[i - 1], runs[i], runs[i + 1]
            # fixes or small changes inside feature work, small changes inside bug-fix work
            inside = (prev[0] == nxt[0] == "C" and cur[0] != "C") or (prev[0] == nxt[0] == "D" and cur[0] == "N")
            if inside and len(cur[1]) < SPRINKLE and close(prev, cur) and close(cur, nxt):
                prev[1] += cur[1] + nxt[1]
                del runs[i:i + 2]
                merged = True
                break
        if merged:
            continue
        for i in range(1, len(runs)):
            prev, cur = runs[i - 1], runs[i]
            if prev[0] == "D" and cur[0] == "N" and len(cur[1]) < SPRINKLE and close(prev, cur):
                prev[1] += cur[1]
                del runs[i]
                merged = True
                break
    return [g for _, g in runs]


def split(rows, pubs):
    """[(version, time, commits)] for each version so far, and the commits not yet in one.
    Before the first publish, each batch of the history is a 0.0.x version; from it on, a
    version is a publish (a tag) and holds the commits since the version before it."""
    until = pubs[0][1] - 1 if pubs else float("inf")
    early = [r for r in rows if r["at"] <= until]
    out, v = [], (0, 0, 0, 0, 0)
    for g in batches(early):
        v = step(v, {r["part"] for r in g})
        out.append((v, g[-1]["at"], g))
    i = len(early)
    for pv, at in pubs:
        held = []
        while i < len(rows) and rows[i]["at"] <= at:
            held.append(rows[i]); i += 1
        out.append((pv, at, held))
    return out, rows[i:]


def utc_day(at):
    # in UTC, so the changelog reads the same whichever machine writes it
    return datetime.datetime.fromtimestamp(int(at), datetime.timezone.utc).date().isoformat()


def section(v, at, held, prev=None):
    day = utc_day(at)
    lines = [f"## {fmt(v)}  ·  {day}" if v else "## Unreleased", ""]
    if held:
        first = utc_day(held[0]["at"])
        last = utc_day(held[-1]["at"])
        span = first if first == last else f"{first} to {last}"
        lines += [f"{len(held)} commit{'' if len(held) == 1 else 's'}, {span}.", ""]
    elif v and prev:
        lines += [f"Nothing new since {fmt(prev)}: the code as it was then, released as {fmt(v)}.", ""]
    for part, title in GROUPS:
        items = [r for r in reversed(held) if r["part"] == part]
        if not items:
            continue
        lines += [f"### {title} ({len(items)})", ""]
        for r in items:
            d = utc_day(r["at"])
            lines.append(f"- {d}  {r['repo']}: {r['subject']}")
        lines.append("")
    return lines


def changelog(done, pending=None, unreleased=None):
    lines = ["# Changelog", "",
             "Every version of Aequalyn, newest first, and the commits it brought, from all of its "
             "repositories: `A.B.C.D-N`, where C moves for features, D for only bug fixes and -N for "
             "only small changes (see VERSIONING.md). The 0.0.x versions are reconstructed from the "
             "history (a run of feature commits, then of bug fixes, then of small changes), not "
             "releases people received. Written by `scripts/version.py`.", ""]
    if unreleased:
        lines += section(None, unreleased[-1]["at"], unreleased)
    every = done + ([pending] if pending else [])
    for i in range(len(every) - 1, -1, -1):
        v, at, held = every[i]
        lines += section(v, at, held, every[i - 1][0] if i > 0 else None)
    return "\n".join(lines).rstrip() + "\n"


def tag_all(paths, push):
    """vVERSION on the head of every repository, so stable finds the same version in each"""
    version = (ROOT / "VERSION").read_text().strip()
    parse(version)
    tag = "v" + version
    problems = []
    for name, path in paths.items():
        run = lambda *a: subprocess.run(["git", "-C", str(path), *a], capture_output=True, text=True)
        if run("status", "--porcelain").stdout.strip():
            problems.append(f"{name}: has uncommitted changes")
        run("fetch", "-q", "origin")
        head, up = run("rev-parse", "HEAD").stdout.strip(), run("rev-parse", "@{u}").stdout.strip()
        if not up or head != up:
            problems.append(f"{name}: its head is not what origin has (push or pull first)")
        if run("rev-parse", "-q", "--verify", "refs/tags/" + tag).returncode == 0 \
                or run("ls-remote", "--exit-code", "--tags", "origin", "refs/tags/" + tag).returncode == 0:
            problems.append(f"{name}: already has {tag}")
    if problems:
        sys.exit(f"not tagging {tag}:\n  " + "\n  ".join(problems))
    for name, path in paths.items():
        subprocess.run(["git", "-C", str(path), "tag", tag], check=True)
        if push:
            subprocess.run(["git", "-C", str(path), "push", "-q", "origin", tag], check=True)
    print(f"{tag} on {len(paths)} repositories" + ("" if push else "; push them with --push, or git push origin " + tag + " in each"))


def release(version, push):
    """released/vVERSION on the commit of vVERSION in this repository: the stable channel takes
    the newest version that is A.B.0.0 or marked released, and finds its tag on every repository"""
    v = parse(version)
    tag = "v" + fmt(v)
    run = lambda *a: subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True)
    if run("rev-parse", "-q", "--verify", "refs/tags/" + tag).returncode != 0:
        sys.exit(f"{tag} is not published here: publish and tag it first (scripts/version.py tag)")
    if v[2:] == (0, 0, 0):
        print(f"{fmt(v)} is A.B.0.0: it is released already, stable gets it without a mark")
        return
    mark = "released/" + tag
    if run("rev-parse", "-q", "--verify", "refs/tags/" + mark).returncode == 0:
        sys.exit(f"{fmt(v)} is marked released already")
    subprocess.run(["git", "-C", str(ROOT), "tag", mark, tag + "^{commit}"], check=True)
    if push:
        subprocess.run(["git", "-C", str(ROOT), "push", "-q", "origin", mark], check=True)
    print(f"{fmt(v)} released" + ("" if push else f"; push it with --push, or git push origin {mark}"))


def main(argv):
    p = argparse.ArgumentParser(description="Aequalyn's version, one per published update")
    p.add_argument("command", nargs="?", default="current", choices=["current", "next", "changelog", "write", "publish", "tag", "release"])
    p.add_argument("version", nargs="?", help="A.B.0.0: start a new release line")
    p.add_argument("--repo", action="append", default=[], help="name=path of a repository")
    p.add_argument("--push", action="store_true", help="tag, release: push the tags to origin")
    args = p.parse_args(argv)

    if args.command == "release":
        return release(args.version or (ROOT / "VERSION").read_text().strip(), args.push)
    paths = {name: (ROOT if name == "core" else ROOT.parent / d) for name, d in REPOS.items()}
    for spec in args.repo:
        name, _, path = spec.partition("=")
        if name not in REPOS:
            sys.exit(f"no repository called {name}: {', '.join(REPOS)}")
        paths[name] = pathlib.Path(path).expanduser()
    missing = [n for n, path in paths.items()
               if subprocess.run(["git", "-C", str(path), "rev-parse"], capture_output=True).returncode]
    if missing:
        sys.exit("missing, give them with --repo name=path: " + ", ".join(f"{n} ({REPOS[n]})" for n in missing))

    if args.command == "tag":
        return tag_all(paths, args.push)

    rows, pubs = read_commits(paths), publishes()
    done, since = split(rows, pubs)
    last = done[-1][0] if done else (0, 0, 0, 0, 0)
    if args.version:
        nxt = parse(args.version)
        if nxt[2:] != (0, 0, 0) or nxt[:2] <= last[:2]:
            sys.exit(f"a new release line is A.B.0.0 after {fmt(last)}")
    else:
        nxt = step(last, {r["part"] for r in since})

    if args.command == "current":
        print(fmt(last) + (f"+{len(since)}" if since else ""))
    elif args.command == "next":
        if since:
            print(fmt(nxt))
        elif not pubs:
            print(f"every commit is a 0.0.x version until the first publish, now {fmt(last)}; "
                  "the first release starts a release line: publish 0.1.0.0")
        else:
            print("nothing to publish: no commits since " + fmt(last))
    elif args.command == "write":
        (ROOT / "CHANGELOG.md").write_text(changelog(done, unreleased=since))
        (ROOT / "VERSION").write_text(fmt(last) + "\n")
        print(fmt(last) + (f"+{len(since)}" if since else ""))
    else:
        # a new release line can mark the code as it is, with nothing new since the last
        # version (the first one: everything until then is 0.0.x already)
        if not since and not args.version:
            sys.exit("nothing to publish: no commits since " + fmt(last)
                     + ("" if pubs else "; the first release starts a release line: publish 0.1.0.0"))
        pending = (nxt, int(datetime.datetime.now().timestamp()), since)
        text = changelog(done, pending)
        if args.command == "changelog":
            sys.stdout.write(text)
        else:
            (ROOT / "CHANGELOG.md").write_text(text)
            (ROOT / "VERSION").write_text(fmt(nxt) + "\n")
            print(fmt(nxt))


if __name__ == "__main__":
    main(sys.argv[1:])
