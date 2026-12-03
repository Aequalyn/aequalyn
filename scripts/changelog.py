#!/usr/bin/env python3
"""scripts/changelog.py [--write] -- the changelog, one version a day.

Until 0.1.0 is released, Aequalyn is numbered by its days: every day something was committed to
one of its repositories is the next 0.0.x, from 0.0.1 (the first day) on. A release is a version
that is not a 0.0.x one (0.1.0, 0.2.0, 1.0.0, ...).

The repositories read are this one and the ones checked out beside it (aequalyn-shell,
aequalyn-installer, aequalyn-site, ...), as `git log` has them. Without --write it prints the
version of the last day; with --write it writes CHANGELOG.md and VERSION (only while the version
is still a 0.0.x one: a release is set in VERSION by hand, and the days after it are not counted).
"""
import pathlib, re, subprocess, sys
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
REPOS = ["aequalyn", "aequalyn-shell", "aequalyn-installer", "aequalyn-iso", "aequalyn-pkgs",
         "aequalyn-themes", "aequalyn-store", "aequalyn-lockscreens", "aequalyn-site"]
SECTIONS = [("feat", "Added"), ("fix", "Fixed"), ("perf", "Changed"), ("refactor", "Changed"),
            ("revert", "Changed"), ("docs", "Documentation"), ("style", "Maintenance"), ("test", "Maintenance"),
            ("build", "Maintenance"), ("ci", "Maintenance"), ("chore", "Maintenance")]
ORDER = ["Added", "Changed", "Fixed", "Documentation", "Maintenance", "Other"]
SUBJECT = re.compile(r"^(?P<type>[a-z]+)(?:\((?P<scope>[^)]*)\))?!?:\s*(?P<text>.+)$")


def commits(repo):
    out = subprocess.run(["git", "-C", str(repo), "log", "--no-merges", "--format=%ad%x09%s", "--date=short"],
                         capture_output=True, text=True).stdout
    for line in out.splitlines():
        day, _, subject = line.partition("\t")
        if day and subject:
            yield day, subject


def main(argv):
    days = defaultdict(lambda: defaultdict(list))
    for name in REPOS:
        repo = ROOT if name == "aequalyn" else ROOT.parent / name
        if not (repo / ".git").exists():
            continue
        for day, subject in commits(repo):
            m = SUBJECT.match(subject)
            kind = dict(SECTIONS).get(m.group("type"), "Other") if m else "Other"
            scope = (m.group("scope") or "") if m else ""
            text = m.group("text") if m else subject
            where = name.replace("aequalyn-", "") if name != "aequalyn" else "core"
            label = f"**{scope}** ({where})" if scope else f"({where})"
            days[day][kind].append(f"- {label}: {text}")
    order = sorted(days)
    version = f"0.0.{len(order)}"
    current = (ROOT / "VERSION").read_text().strip() if (ROOT / "VERSION").exists() else ""
    if "--write" not in argv:
        print(version)
        return 0
    if current and not current.startswith("0.0."):
        print(f"VERSION is {current}, a release: set the next one by hand", file=sys.stderr)
        return 1
    lines = ["# Changelog", "",
             "Aequalyn is numbered by its days until 0.1.0, its first release: each day something was",
             "committed to one of its repositories is the next 0.0.x. Written by `scripts/changelog.py --write`.", ""]
    for n, day in reversed(list(enumerate(order, 1))):
        lines += [f"## 0.0.{n} - {day}", ""]
        for kind in ORDER:
            if days[day][kind]:
                lines += [f"### {kind}", ""] + days[day][kind] + [""]
    (ROOT / "CHANGELOG.md").write_text("\n".join(lines))
    (ROOT / "VERSION").write_text(version + "\n")
    print(version)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
