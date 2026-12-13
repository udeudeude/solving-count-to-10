# H619: genuine FOUR STANDARD illegal eighth-count certificate, corrected omniscient oracles

December 13, 2026. [Frozen before implementation](H619_FROZEN_FOUR_GHOST_ORACLE_RULE_AUDIT.md) · [source unit tests](test_h619_four_ghost_oracles.py) · [dedicated GitHub independent oracle checks](https://github.com/udeudeude/solving-count-to-10/actions/runs/49076805529).

## Exact physically valid counterexample against a *schedule validator*

The original deck contains three copies each of ranks 1..10 and is dealt to FOUR with sizes **8/8/7/7**. All four players must play simultaneously for **only seven** legal rounds; the two unplayed cards in the longer hands cannot participate in an eighth counting row.

Here is an explicit physical allocation (the rows define each player's initial hand by its column; the eighth is a **bookkeeping** extension, not legal play):

| Round | Seat 0 | Seat 1 | Seat 2 | Seat 3 | Count target after this row |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 2 | 3 | 4 | 5 |
| 2 | 5 | 6 | 7 | 8 | 9 |
| 3 | 9 | 1 | 2 | 3 | 10 |
| 4 | 10 | 10 | 4 | 5 | 10 |
| 5 | 1 | 2 | 3 | 4 | 10 |
| 6 | 5 | 6 | 7 | 7 | 10 |
| 7 | 8 | 8 | 9 | 9 | **10: genuine game loses** |
| 8, **illegal** | 10 | 6 | absent | absent | 11, false positive |

A direct independent multiset check confirms each of ten ranks occurs **exactly three times** in the 30 physical cards. No card is created, no copy borrowed. This does **NOT** prove that this initial hand is intrinsically unwinnable in seven rounds under some different schedule. It proves that the specific eight-row claimed winning certificate is not legal and a routine accepting it as a valid STANDARD victory is unsound.

Prior `global_oracle.replay_schedule` and `omniscient_oracle.independent_replay` replayed all eight rows as though the leftover two cards counted; they would report a win for the above witness. Both integer solvers admitted eighth-round counted events by default, and the independent standard-library `combinatorial_oracle.exact_matching_plan` also admitted eight counting rounds for FOUR.

## H619 source corrections

Committed atomic source changes to all three independently implemented oracle paths:

1. Both full-deck replay auditors still verify all 30 physical cards but **assess victory only by the first seven FOUR rounds**; FIVE/SIX retain six/five.
2. Both mixed-integer oracle searches may retain the eighth row solely to place unused long-seat cards for internal mathematical convenience, but their last allowed *counted* round defaults to **7**, and callers requesting `max_win_rounds=8` or `count_by_round=8` for FOUR receive a clear exception.
3. The pure-standard-library exhaustive scheduler bounds FOUR counting-event search to seven, and its independent constructed-schedule replay ignores the noncounting bookkeeping row8.

[H619 atomic three-oracle patch](https://github.com/udeudeude/solving-count-to-10/commit/e2687fd946d73a80209d02a9bc784f1c7cb3b029) · [dedicated skeptical source workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/49076805529). New tests include the exact counterfeit witness, original `game.play` refusal of illegal eighth play, explicit eight-round deadline rejection, and a previously established genuinely legal seven-row win with a full-deck extension. The dedicated run must PASS before attributing independent test verification.

**Scientific impact:** This is a *certified validator/decision-rule defect*, not a measured degradation of the FOUR H384 legal champion, whose actual champion evaluation already uses a separate original seven-row engine. Earlier numerical FOUR omniscient feasibility claims that passed through one of the uncorrected all-eight-round solvers need fresh source verification; this bug does not tell us how many previous random deals were misclassified (possibly zero), nor does it invalidate appropriately deadline-constrained earlier results.

No FIVE/SIX change in allowed rounds, no protected championship holds consumed, no retroactive seven-day pilot credit, no THREE two-distinct-card optimization. The next strongest research after verification is original FOUR exact physical oracle checks and newly precommitted legal, earlier cooperative protocols rather than retrospective false wins.
