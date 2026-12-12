# H581: Exact local pair atlas, and a global rank-matching obstruction

**December 12, 2026.** This is FIVE STANDARD full-information mathematics. It rigorously falsifies a tempting shortcut suggested by H580's 99.45% sample certification, and produces a concrete original physical game that the earlier unrestricted H579 solver still wins. No change to legally playable private-hand champions.

## Computer-assisted single-hand theorem

A FIVE seat holds six physical cards. Consider all multisets of six ranks from 1,...,10, with no rank repeated more than three times. There are **4,455** such distinct numerical profiles. Removing one physical card of each of two **different** ranks leaves no more than three cards in any window of three consecutive ranks **if and only if the original six cards do not all lie in a single such window**.

Full enumeration proves this precisely: **73/4,455** profiles have all six ranks inside some three-rank window and have no permissible two-rank reservation pair; **4,382/4,455** do not, and all of them admit at least one pair. The forward obstruction is elementary: a full six-card window still contains at least four after removing just two cards. The reverse implication is a **finite computer-assisted lemma** checked by exhaustive enumeration, independently audited by tests. Do not confuse numerical-profile counts with original physical-deal probabilities.

A simple exact probability crosscheck: for a uniformly random five-player six-card hand, the probability of having all six cards in some three-consecutive-rank window is **665 / 593,775 = 0.1120%**. Each of eight three-rank windows contains nine physical cards, allowing C(9,6)=84 physical six-card selections; neighboring windows overlap in exactly six physical cards, allowing one duplicated six-card selection for each of seven adjacent pairs, and all other intersections are too small. Thus 8*84-7=665, divided by C(30,6)=593,775. This is a hand-level probability, NOT a theorem that H580 works on all deals without this obstruction.

## Global matching counterexample: every hand is individually admissible but FIVE fails H580

The following five hands are an exact partition of the ordinary deck (three copies each of 1,...,10). The two-rank reservation pairs that would leave each hand with no more than three unreserved cards in any rank-three window are shown.

| Seat | Exact original six-card hand | Permitted target rank pairs |
|---|---|---|
| 0 | 3,3,9,9,9,10 | (3,9), (3,10), (9,10) |
| 1 | 2,2,2,4,4,10 | **(2,4) only** |
| 2 | 3,4,5,5,5,6 | **(4,5) only** |
| 3 | 1,1,1,8,8,8 | **(1,8) only** |
| 4 | 6,6,7,7,7,10 | **(6,7) only** |

**Proof of obstruction:** seats 1 and 2 separately have valid local two-rank reservations, but together *must* reserve four different rank representatives and have access to only **{2,4,5}**, three distinct ranks. In particular both demand unique representative rank **4**. That is a genuine Hall-type deficiency in the coupled first representative matching. H580's complete balanced-cap-three search therefore correctly finds NO certificate for this deal, **even though no player has all six cards inside any numerical triple**.

This refutes the tempting universal conjecture that individually feasible two-card reservations always assemble into a globally disjoint choice. A deterministic random-exchange adversarial search from seed 581012 found the witness, with exact options independently reenumerated.

## Yet the actual original game wins

An unrestricted omniscient H579 certificate produces the following physical SIX-round schedule (rows are simultaneous choices of seats 0...4):

| Round | Seat 0 | Seat 1 | Seat 2 | Seat 3 | Seat 4 |
|---|---:|---:|---:|---:|---:|
| 1 | 9 | 2 | 5 | 1 | 7 |
| 2 | 9 | 2 | 5 | 1 | 7 |
| 3 | 3 | 2 | 4 | 1 | 6 |
| 4 | 3 | 4 | 5 | 8 | 6 |
| 5 | 10 | 10 | 6 | 8 | 7 |
| 6 | 9 | 4 | 3 | 8 | 10 |

Counting targets after the six rows are **3, 3, 5, 7, 9, 11**. Every card is owned by its playing seat, each physical card is used exactly once, five cards are simultaneous each row, and the exact canonical original-game engine independently confirms the final win. This is NOT a policy players can execute after a hidden-hand deal.

## Implications for future research

H580's 29,834/30,000 ordinary FIVE successes are genuine sufficient certificates, but this adversarial witness shows two distinct ways the local interval method can fail: a seat's six-card concentration in one numerical triple; **or a global competition for rank representatives even when each hand is locally feasible**. The second possibility was invisible in the 30,000 ordinary FIVE seed cohort: all 166 exclusions there were first-type gross concentration. It is mathematically real, not merely a statistical concern.

Future work should target exact colorful edge matching of two-rank certificates, alternating reassignment cycles, and original unrestricted chronological construction on such deliberately rare hard deals. Never claim certificate failure implies unwinnability. [Exact source](h581_pair_atlas.py) and [independent skeptical proof/original game tests](test_h581_pair_obstruction.py) reproduce the local atlas and obstruction.
