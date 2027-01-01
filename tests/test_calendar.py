#!/usr/bin/env python3
"""aequalyn-calendar: what an .ics says, when it repeats, and what is kept of a link."""
import json
import os
import stat
import subprocess
import sys
import tempfile
import time
from datetime import datetime
from importlib.machinery import SourceFileLoader

os.environ["TZ"] = "Europe/Bucharest"
time.tzset()
HOME = tempfile.mkdtemp()
os.environ["HOME"], os.environ["XDG_STATE_HOME"] = HOME, HOME + "/state"
BIN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bin", "aequalyn-calendar")
C = SourceFileLoader("cal", BIN).load_module()
n = bad = 0


def ok(got, want, what):
    global n, bad
    n += 1
    if got != want:
        bad += 1
        print("FAIL %s\n  got  %r\n  want %r" % (what, got, want))


def ics(*events):
    return "BEGIN:VCALENDAR\r\nX-WR-CALNAME:My work\r\n" + "".join("BEGIN:VEVENT\r\n" + "\r\n".join(e.strip().splitlines()) + "\r\nEND:VEVENT\r\n" for e in events) + "END:VCALENDAR\r\n"


def at(text, lo, hi):
    return [e["start"].strftime("%m-%d %H:%M") for e in sorted(C.happens(text, datetime.fromisoformat(lo), datetime.fromisoformat(hi)), key=lambda e: e["start"])]


JAN = ("2027-01-01", "2027-01-31T23:59:59")
ok(at(ics("DTSTART:20270105T080000Z\nDTEND:20270105T090000Z"), *JAN), ["01-05 10:00"], "UTC, shown here")
ok(at(ics("DTSTART;TZID=America/New_York:20270105T080000"), *JAN), ["01-05 15:00"], "another zone")
ok(at(ics('DTSTART;TZID="W. Europe Standard Time":20270105T080000'), *JAN), ["01-05 09:00"], "Outlook's name for a zone")
ok(at(ics("DTSTART:20270105T080000"), *JAN), ["01-05 08:00"], "no zone: here")
e = list(C.happens(ics("DTSTART;VALUE=DATE:20270105\nDTEND;VALUE=DATE:20270107\nSUMMARY:Trip\\, far\n  away"), datetime(2027, 1, 6), datetime(2027, 1, 6, 23)))
ok([(x["title"], x["allDay"], x["end"].day) for x in e], [("Trip, far away", True, 7)], "days, a folded line, one that began earlier")
ok(at(ics("DTSTART;VALUE=DATE:20270105\nDTEND;VALUE=DATE:20270106"), "2027-01-06", "2027-01-06T23:59:59"), [], "over when the next day begins")
ok(at(ics("DTSTART;TZID=Europe/Bucharest:20261201T090000\nRRULE:FREQ=WEEKLY;BYDAY=MO,WE"), "2027-01-04", "2027-01-13T23:59:59"), ["01-04 09:00", "01-06 09:00", "01-11 09:00", "01-13 09:00"], "every Monday and Wednesday")
ok(at(ics("DTSTART:20270101T090000\nRRULE:FREQ=WEEKLY;INTERVAL=2;COUNT=3"), *JAN), ["01-01 09:00", "01-15 09:00", "01-29 09:00"], "every other week, three times")
ok(at(ics("DTSTART:20270101T090000\nRRULE:FREQ=DAILY;UNTIL=20270104T070000Z"), *JAN), ["01-01 09:00", "01-02 09:00", "01-03 09:00", "01-04 09:00"], "until, the last one in")
ok(at(ics("DTSTART:20261130T090000\nRRULE:FREQ=MONTHLY;BYDAY=-1FR"), *JAN), ["01-29 09:00"], "the last Friday")
ok(at(ics("DTSTART:20261130T090000\nRRULE:FREQ=MONTHLY;BYDAY=2TU"), *JAN), ["01-12 09:00"], "the second Tuesday")
ok(at(ics("DTSTART:20261031T090000\nRRULE:FREQ=MONTHLY"), "2026-11-01", "2027-01-31T23:59:59"), ["12-31 09:00", "01-31 09:00"], "the 31st, when there is one")
ok(at(ics("DTSTART:20261130T090000\nRRULE:FREQ=MONTHLY;BYDAY=MO,TU,WE,TH,FR;BYSETPOS=-1"), *JAN), ["01-29 09:00"], "the last working day")
ok(at(ics("DTSTART;VALUE=DATE:19900112\nRRULE:FREQ=YEARLY"), *JAN), ["01-12 00:00"], "a birthday")
ok(at(ics("DTSTART:20200229T090000\nRRULE:FREQ=YEARLY"), "2027-02-01", "2028-03-01"), ["02-29 09:00"], "the 29th of February")
ok(at(ics("UID:a\nDTSTART:20270104T090000\nRRULE:FREQ=DAILY;COUNT=4\nEXDATE:20270105T090000", "UID:a\nRECURRENCE-ID:20270106T090000\nDTSTART:20270106T150000"), *JAN), ["01-04 09:00", "01-06 15:00", "01-07 09:00"], "one left out, one moved")
ok(at(ics("DTSTART;TZID=Europe/Bucharest:20260320T090000\nRRULE:FREQ=WEEKLY"), "2026-03-27", "2026-04-03T23:59:59"), ["03-27 09:00", "04-03 09:00"], "the same hour after the clocks change")
ok(at(ics("DTSTART:20270105T090000\nSTATUS:CANCELLED"), *JAN), [], "a cancelled one")
ok(at(ics("DTSTART:20270105T090000\nRRULE:FREQ=SECONDLY"), *JAN), ["01-05 09:00"], "a rule not understood shows its first time")
ok(at(ics("SUMMARY:no start", "DTSTART:rubbish", "DTSTART:20270105T090000\nBEGIN:VALARM\nDTSTART:20270109T090000\nEND:VALARM"), *JAN), ["01-05 09:00"], "broken ones are passed over")
t0 = time.time()
at(ics("DTSTART:19700101T000000\nRRULE:FREQ=DAILY"), *JAN)
ok(time.time() - t0 < 2, True, "a long one is quick")

link = lambda p: list(C.happens(ics("DTSTART:20270105T090000\n" + p), datetime(2027, 1, 1), datetime(2027, 1, 31)))[0]
ok(link("DESCRIPTION:Join: https://us02web.zoom.us/j/123?pwd=a.b\\nBye")["call"], "https://us02web.zoom.us/j/123?pwd=a.b", "Zoom, in the text")
ok(link("X-GOOGLE-CONFERENCE:https://meet.google.com/abc-defg-hij")["call"], "https://meet.google.com/abc-defg-hij", "Meet")
x = link("LOCATION:https://teams.microsoft.com/l/meetup-join/19%3ameeting_x/0")
ok((x["call"][:40], x["place"]), ("https://teams.microsoft.com/l/meetup-joi", ""), "Teams, as the place")
ok((link("LOCATION:Room 4\\, upstairs")["place"], link("URL:https://example.com/zoom.us/j/1")["call"]), ("Room 4, upstairs", ""), "a room, and a page that only looks like a call")
ok(link("URL:http://meet.google.com/abc-defg-hij")["call"], "", "never without https")


def run(*a, **k):
    r = subprocess.run([sys.executable, BIN, *a], capture_output=True, text=True, **k)
    return r.returncode, r.stdout.strip(), r.stderr.strip()


f = HOME + "/my.ics"
open(f, "w").write(ics("DTSTART:20270105T090000\nSUMMARY:Dentist"))
ok(run("add", "", "#ff8800", input=f + "\n"), (0, "My work", ""), "a file, by its own name")
ok(run("add", "x", input=f)[0], 1, "not twice")
for s in ("http://example.com/a.ics", "ftp://x/y", "javascript:1", "", "https://calendar.google.com/calendar/u/0/r"):
    ok(run("add", "x", input=s)[0], 1, "refused: " + s)
cals = json.loads(run("list")[1])
ok([(c["name"], c["colour"], c["where"], "source" in c) for c in cals], [("My work", "#ff8800", "my.ics", False)], "the list keeps the link to itself")
ok([e["title"] for e in json.loads(run("events", "2027-01-05", "2027-01-05")[1])], ["Dentist"], "its events")
ok([stat.S_IMODE(os.stat(p).st_mode) for p in (C.DIR, C.LIST)], [0o700, 0o600], "for this account only")
os.remove(f)
run("sync")
ok((json.loads(run("list")[1])[0]["error"] != "", len(json.loads(run("events", "2027-01-05", "2027-01-05")[1]))), (True, 1), "it can't be read: said, and the last one stays")
run("remove", cals[0]["id"])
ok((run("list")[1], sorted(os.listdir(C.DIR))), ("[]", ["calendars.json"]), "removed with what was read")
print("calendar: %d checks, %d failed" % (n, bad))
sys.exit(1 if bad else 0)
