# H96: A one- or two-seat repair certificate for the last opening round

**Status:** exact finite-state FULL-INFORMATION DIAGNOSTIC, not a playable
strategy and not a global optimum. Prior rounds are fixed, using the currently
confirmed four-, five-, and six-player STANDARD champions.

For a fixed real physical deal, each seat has one opening decision in the
last round before its final two mandatory reveals (round six for FOUR,
round four for FIVE, round three for SIX). The auditor first asks whether
an omniscient team can win with that opening left untouched. If not, it
enumerates every alternate card from the hand of each individual seat, with
all the other seats' simultaneous decisions frozen; it independently checks
all legal two-round terminal continuations after each change. If none works,
it enumerates all combinations of TWO changed seats.

Thus distance 1 or 2 is the exact minimum number of changed opening-seat
values under a frozen earlier prefix, with a physical winning witness.
A result of no solution within two is *not* a claim that no larger
intervention or different earlier strategy could work. The original game
engine is independently used to replay selected winning witnesses.

A required number already exhausted before the chosen opening round cannot
be revived by changing that later round. This is a mathematical
impossibility certificate, not a simulated observation.

## Unorthodox hypothesis H96

A seemingly irreversible endgame loss may be repairable by replacing just
ONE player's last opening card. If common, the right new strategy might be
targeted early risk detection and delegation rather than elaborate
communication. Especially relevant to SIX, where an exact independent H95
atlas found 593 omnisciently salvageable terminal coordination misses
among 3,000 tested deals, versus 290 in FIVE.

This study uses two independent 1,000-deal DEVELOPMENT cohorts separately
for each of FOUR, FIVE and SIX, a source-engine skeptic prerequisite, and
records representative exact physical seeds. The candidate "repairs" are
**not** implementable instructions using the real opponents' hidden hands,
and cannot be promoted as team strategies. A confirmed playable improvement
would require a newly frozen predeal policy and independent untouched
paired-deal validation.

Implementation: [last_opening_rescue_standard.py](last_opening_rescue_standard.py);
skeptical checks: [test_last_opening_rescue_standard.py](test_last_opening_rescue_standard.py);
[workflow](.github/workflows/last-opening-rescue-standard.yml).
