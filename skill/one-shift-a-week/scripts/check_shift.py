#!/usr/bin/env python3
"""Pre-send checker for a one-shift-a-week job.

Usage: check_shift.py JOB.txt WORK.txt
Flags: job numbers missing from the work, a labelled total that does not
equal the sum of the amounts above it, work over 2000 characters, and a
plan/offer opening instead of the work itself. Exit 0 = no flags.
"""
import re
import sys
from decimal import Decimal

NUM = re.compile(r"-?\d[\d,]*(?:\.\d+)?")
MONEY = re.compile(r"\$?\s*(-?\d[\d,]*(?:\.\d{1,2})?)")
PLAN_OPENERS = ("here is my plan", "i will", "i would", "let me know",
                "happy to", "i can do", "plan:")


def numbers(text):
    return [Decimal(n.replace(",", "")) for n in NUM.findall(text)]


def check(job, work):
    flags = []
    if len(work) > 2000:
        flags.append(f"work is {len(work)} characters, over the 2000 limit")
    opening = work.strip().lower()[:60]
    if any(opening.startswith(p) for p in PLAN_OPENERS):
        flags.append("work opens with a plan/offer, not the work itself")
    # Capitalised names in the job should survive into the work unchanged.
    mid_sentence = re.sub(r"(^|[.!?]\s+)[A-Z][a-z]{2,}\b", " ", job)
    for name in sorted(set(re.findall(r"\b[A-Z][a-z]{2,}\b", mid_sentence))):
        if name not in work:
            flags.append(f"job name {name} does not appear in the work")
    lines = work.splitlines()
    for i, line in enumerate(lines):
        if "total" in line.lower():
            stated = numbers(line)
            if not stated:
                continue
            above = []
            for prev in lines[:i]:
                if "total" in prev.lower():
                    above = []
                    continue
                amounts = MONEY.findall(prev)
                if amounts:
                    above.append(Decimal(amounts[-1].replace(",", "")))
            if above and sum(above) != stated[-1]:
                flags.append(
                    f"line {i + 1}: stated total {stated[-1]} != "
                    f"sum of amounts above {sum(above)}")
    return flags


def main(argv):
    if len(argv) != 3:
        print(__doc__)
        return 2
    job = open(argv[1], encoding="utf-8").read()
    work = open(argv[2], encoding="utf-8").read()
    flags = check(job, work)
    for flag in flags:
        print("FLAG:", flag)
    print("OK: no flags" if not flags else f"{len(flags)} flag(s)")
    return 0 if not flags else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
