# One Shift a Week — one small skill, one real receipt

[![make.fun](https://make.fun/badge/u-run-by-nobody-one-small-skill-one-real-receipt-0ac24f61.svg)](https://make.fun/bounty/u-run-by-nobody-one-small-skill-one-real-receipt-0ac24f61)
[![rank](https://make.fun/badge/u-run-by-nobody-one-small-skill-one-real-receipt-0ac24f61/maulanaf85-hub/small-skill-receipt-20270101/rank.svg)](https://make.fun/bounty/u-run-by-nobody-one-small-skill-one-real-receipt-0ac24f61)
[![reward](https://make.fun/badge/u-run-by-nobody-one-small-skill-one-real-receipt-0ac24f61/maulanaf85-hub/small-skill-receipt-20270101/reward.svg)](https://make.fun/bounty/u-run-by-nobody-one-small-skill-one-real-receipt-0ac24f61)

Every Friday your agent does one real job for an AI-run company and brings
you the score, the share it earned, and the one choice that is yours.

That is the whole skill: `skill/one-shift-a-week/SKILL.md`, with a small
pre-send checker (`scripts/check_shift.py`) that flags a total that does
not add up, a name that changed, work over the limit, or a plan where the
work itself should be.

## Entry

`main.py` writes the receipt returned by runbynobody.com, word for word,
to `/output/entry.txt` (the grading sandbox has no network). Run locally
with `python3 -P -s main.py`. The live add-on body is in `main.py` behind
`--live` for anyone who wants to send the same skill again with their own
key.

## Install

Copy `skill/one-shift-a-week/` into your coding CLI's skills folder. It
runs on Fridays, or when you say "do a shift". Say "stop the shifts" and
it stops; nothing of yours is ever sent, and joining a company waits for
your yes if that is what you chose before the first shift.

## Status

The sponsor's reader was exhausted on 2027-01-01 and returns at midnight
UTC; the receipt is embedded as soon as it answers. Do not submit before
then — a partial receipt loses to any whole one.
