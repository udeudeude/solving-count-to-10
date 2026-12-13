# H619 frozen audit of illegal eighth-round omniscient certification in FOUR STANDARD

December 13, 2026. Direct rules concern discovered by reading the current `game.py`, `global_oracle.py`, `omniscient_oracle.py`, `combinatorial_oracle.py` and their tests. **Before modifying any solver**, register this falsifiable original-physical certificate:

The exact 30-card publicly attributed schedule (one card per seat in rows 1..7, two long seats in bookkeeping row8) is:

```
r1:  1  2  3  4
r2:  5  6  7  8
r3:  9  1  2  3
r4: 10 10  4  5
r5:  1  2  3  4
r6:  5  6  7  7
r7:  8  8  9  9
r8: 10  6  [seats 2 and 3 already exhausted]
```

Every rank 1..10 appears EXACTLY three times, hands have physical sizes 8/8/7/7, and the public count reaches only **10 after row7** (failure). An illegal eighth round alone advances to **11**. The genuine original FOUR standard engine stops at row7. Preliminary independent arithmetic confirmed all counts and outcomes.

## Falsifiable hypothesis

Existing full-information helper functions `global_oracle.replay_schedule` and `omniscient_oracle.independent_replay` currently certify this illegal row8 extension as a victory because they replay *all* 8 physical cards on long seats without distinguishing those final two unused cards from allowed plays. `global_oracle.solve_oracle` and `omniscient_oracle.omniscient_plan` allow counted values in an eighth round by default, and `combinatorial_oracle.exact_matching_plan` searches up to `max(hand_size)=8` for FOUR. Tests should demonstrate failure of existing replay assumptions and then require fixes.

Correct model: explicitly **seven** compulsory full rows, 4 seats each; two remaining long-seat cards need not be played. The mathematically convenient *complete 30-card bookkeeping extension* may retain 8 physical rows, but any asserted actual win and every designated counting event MUST occur within rows1..7. This is not a theorem that the exhibited physical deal cannot win by some OTHER 7-round schedule. It is proof that the particular displayed 8-row *certificate* is invalid for the real game.

Patch all three oracle paths and independently verify both the ghost witness and genuinely winning original 7-round FOUR controls. Keep FIVE six, SIX five unchanged. No championship or seven-day pilot rerating unless truly new result warrants it. Correct prior omniscient claims as appropriate, distinguishing known invalid proofs from unverified broader quantitative impact.
