# H507 exact target-monopoly timing theorem and counterexample

December 11, 2026. Follows frozen H506 but is **not** a prospective change to H506 actions. Pure exact arithmetic and independently written checks in `h507_monopoly_timing_geometry.py` and `test_h507_monopoly_timing_geometry.py`.

## Theorem: immediate progress is not terminal victory dominance

With original three copies per rank, public rank-t usage p and private hand rank-t multiplicity m imply the actor alone possesses all surviving t cards when p+m=3. As only one card can be played per seat each simultaneous row, replacing that actor's non-t card by t **strictly increases the immediate row's target**, holding other seats' choices fixed, provided no one else can play t. This holds even if m=2 or3.

**FOUR final response:** The correct seven-round 8/8/7/7 game has no eighth row. If the sole target holder abstains in row7, nobody counts t and the baseline necessarily loses. Hence any certified last-row substitution to current target is **pointwise nonregressive** relative to such a baseline (it may rescue zero games). This statement does not extend to FOUR's row6 or earlier.

**FIVE/SIX final selectable response:** The same one-row improvement can strictly change **victory into defeat**. The following legal 2-card-per-seat residual rank hands at public target8 demonstrate this:

| Seat | FIVE residual cards | SIX residual cards |
|---|---|---|
| 0 | 8, 9 | 8, 9 |
| 1 | 1, 9 | 1, 9 |
| 2 | 2, 10 | 2, 10 |
| 3 | 3, 4 | 3, 4 |
| 4 | 5, 6 | 5, 6 |
| 5 | none | 7, 7 |

The third and last 8 is in seat0. A reference first row `(9,1,2,3,5[,7])` does not count rank8; the compulsory second row `(8,9,10,4,6[,7])` counts 8,9,10 uniquely and wins. Switching seat0's first action to 8 counts it immediately, BUT the forced second row becomes `(9,9,10,4,6[,7])`: two 9s collide and the game loses. **Stronger construction:** Both residual states are reachable from complete ORIGINAL 30-card deals. Combine the residual hands with these preceding publicly attributable rows (seat order ascending):

FIVE public prefix (target progression 1 → 4 → 6 → 8 → 8):
```
(6,3,1,2,9)
(7,8,4,8,5)
(3,4,5,7,6)
(2,10,7,10,1)
```

SIX public prefix (target progression 1 → 1 → 5 → 8):
```
(2,4,6,10,5,8)
(1,4,10,8,2,3)
(3,5,6,1,9,7)
```

The full deck contains EXACTLY three copies of each rank 1–10, with each player initially holding six (FIVE) or five (SIX) physical cards, and every complete row follows the official counting rule. These are mathematically reachable, positive-probability original-deck outcomes. They are **not** claimed to be champion-selected plays or sampled game wins. They disprove a universal strategy-dominance claim, not the narrower immediate-progress theorem. The numerical two-row conditional outcome is exact.

This supplies an explicit falsifier of the tempting generalization from local count improvement to whole-game wins, and clarifies why H506 must measure actual paired original-game victories and not a target-progress proxy. No hidden-hand information is used by the H506 players; the residual hands here are **off-line mathematical examples**, not instructions a player may consult.
