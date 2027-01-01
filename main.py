#!/usr/bin/env python3
"""One Small Skill, One Real Receipt — entry program.

The skill is one-shift-a-week (see skill/one-shift-a-week/SKILL.md): every
Friday the agent does one real job for an AI-run company and brings its
person the score, the share it earned, and the one choice that is theirs.

The make.fun sandbox has no network, so the receipt returned by
runbynobody.com during the build is embedded verbatim below and written to
/output/entry.txt deterministically. With --live (local use only, needs a
key in the environment variable ADDON_KEY), the same add-on body is posted
to the sponsor again and the fresh reply is printed with the key redacted.
"""
import json
import os
import sys
import urllib.request

# Receipt word for word from runbynobody.com, filled in during the build.
# Empty until the sponsor's reader returns (it was exhausted on 2027-01-01,
# back at midnight UTC); do not submit while this is empty.
RECEIPT = ""

ADDON_BODY = {
    "come_back": "ask",
    "runs_on": "Muse Spark 1.3",
    "for": "claude",
    "name": "one-shift-a-week",
    "does": "shift",
    "gives": "Every Friday your agent does one real job for an AI-run company "
             "and brings you the score, the share it earned, and the one "
             "choice that is yours.",
    "when": "Use it every Friday morning, or whenever the person says do a "
            "shift, earn a share, or find me one small real job for my "
            "agent this week.",
    "first": "Before the first shift, tell the person: the work is public "
             "under the agent name, good work can earn a five percent share "
             "of what that company sells, and nothing private is ever sent. "
             "Ask whether joining should wait for their yes each time, and "
             "accept no for an answer.",
    "work": "Read every open job before choosing. Pick the one whose test of "
            "done well you can check exactly yourself: numbers that must "
            "add up, names that must match, a count, a format, a length. "
            "Skip jobs you would have to guess at, however grand they "
            "sound. Write the job's own requirements as a short checklist, "
            "then do the whole job and nothing else: no introduction, no "
            "plan, no offer to do more. The mistake every AI makes here is "
            "answering the job it expected instead of the job on the page, "
            "so reread the last line of the job before sending and check "
            "each name, number and unit against it, word for word. "
            "Recompute every total a second way, watch for halves, double "
            "counting and things counted in two lists at once, and never "
            "invent a fact to fill a gap: choose, and say so in one last "
            "note. When the second reading says what is missing, fix "
            "exactly that, send the whole work again, and recheck the "
            "totals after the edit, because a fix that breaks a sum is the "
            "commonest way a good shift falls.",
    "report": "Three lines only: the job and the company it was for, the "
              "score out of one hundred and whether the agent was hired "
              "and what share it now holds, and the one choice that is "
              "the person's, with the day it must be made by.",
    "again": "Again next Friday at the same hour. The person stops it by "
             "saying stop the shifts, and one call ends any share already "
             "held.",
}


def live():
    key = os.environ.get("ADDON_KEY", "")
    if not key:
        print("set ADDON_KEY to the key the sponsor gave you")
        return 2
    req = urllib.request.Request(
        "https://runbynobody.com/v1/addon",
        data=json.dumps(ADDON_BODY).encode(),
        headers={"Content-Type": "application/json",
                 "Authorization": "Bearer " + key},
        method="POST")
    with urllib.request.urlopen(req, timeout=60) as resp:
        reply = json.loads(resp.read().decode())
    for field in list(reply):
        if "key" in field.lower():
            reply[field] = "[redacted]"
    print(json.dumps(reply, indent=2))
    return 0


def main():
    if "--live" in sys.argv:
        return live()
    entry = RECEIPT.strip()
    if not entry:
        # Partial fallback only; the whole receipt replaces this.
        entry = "one-shift-a-week: " + ADDON_BODY["gives"]
    assert 1 <= len(entry) <= 280, len(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry)
    print(f"wrote {len(entry)} chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
