# H583: All ten ranks claimable, no forced player, yet no global H580 reservation

**December 12, 2026. FIVE STANDARD.** This is a precise perfect-information **counterexample to a proposed H580 certificate extension**, not to game solvability. Source: [h583_rainbow_hall.py](h583_rainbow_hall.py). Canonical-engine and mathematical skeptics: [test_h583_rainbow_hall.py](test_h583_rainbow_hall.py). H580 is a sufficient rank-window certificate: every seat reserves two **different** numerical representatives such that every three-consecutive-rank window contains at most three of its remaining cards; the ten reservations must cover ranks 1–10 without overlap.

## Constructive exact counterexample

Five original physical hands, all 30 cards, three copies of each rank:

| Seat | Hand | Every admissible H580 local rank pair | Count |
|---|---|---|---:|
| 0 | 6,7,7,8,9,9 | (7,8), (7,9), (8,9) | 3 |
| 1 | 5,5,6,6,10,10 | (5,6), (5,10), (6,10) | 3 |
| 2 | 2,2,3,3,4,5 | (2,3), (2,4), (3,4) | 3 |
| 3 | 4,4,7,8,8,9 | (4,7), (4,8), (4,9), (7,8), (7,9), (8,9) | 6 |
| 4 | 1,1,1,2,3,10 | (1,2), (1,3), (2,3) | 3 |

**Theorem (counterexample).** Every seat has at least THREE distinct admissible rank pairs, with no forced choice, and **every one of ranks 1–10 is individually claimable** in some seat's valid pair. In fact, every menu is a **complete graph** on its own individually eligible rank set, so there are no within-seat pair incompatibilities beyond the rank sets. Nevertheless, seats **{0,2,3,4} collectively have access only to {1,2,3,4,7,8,9}**, seven distinct ranks, while collectively requiring EIGHT reserved ranks. The cardinality-8 versus 7 Hall deficiency makes an H580 global assignment **mathematically impossible**. An independent exhaustive colorful-pair dynamic program agrees. This defeats the precise stronger conjecture left open after H582, including its full-rank-cover and no-forced-pair hypotheses. It does **not** mean an impossible original game.

## Explicit original six-round winner

A full-information play schedule independently verified by physical card-stock and singleton-count replay:

| Round | Seat 0 | Seat 1 | Seat 2 | Seat 3 | Seat 4 | Target after |
|---|---:|---:|---:|---:|---:|---:|
|1|6|5|2|4|1|3|
|2|7|10|2|7|1|3|
|3|9|10|3|8|1|4|
|4|9|5|3|4|2|6|
|5|7|6|4|8|3|9|
|6|8|6|5|9|10|11|

All cards are actually possessed by their seat, played once, one per player per round. Four, five, and six-player engine limits must remain 7, 6, and 5 rounds respectively; the FOUR 8/8/7/7 game leaves two cards unplayed. Canonical original game replay is in the skeptical test. **The full-information rescue does not supply a legally playable hidden-hand strategy.**

## Further independent finite evidence

The complete 4,455-profile six-card numerical atlas, weighted by exactly 593,775 physically distinct six-card selections, gives the following exact pairs-per-hand profile frequencies: **0:73, 1:273, 2:12, 3:842, 4:102, 5:729, 6:954, 7:6, 8:72, 9:342, 10:840, 15:210**. Physical frequencies: **0:665, 1:2,989, 2:324, 3:22,986, 4:2,754, 5:36,693, 6:68,094, 7:1,458, 8:17,496, 9:83,106, 10:204,120, 15:153,090**. Thus **589,797/593,775 (99.3300%)** individual physical hands have at least three pair choices, but this does not establish global sufficiency. The eligible-pair graph on its own eligible ranks is a clique for 3,192 profiles, and otherwise misses exactly 1, 2, or 3 clique edges in **1,083 / 174 / 6** profiles. This is a **finite, auditable computer-assisted property**, not a pen-and-paper proof.

All **135** distinct single reciprocal swaps of the witness have been enumerated: 105 become H580-certifiable while retaining full-rank coverage and at least three choices per seat; **10 remain counterexamples with the same two robustness conditions**. This is a local exact neighborhood, not a statistical sample.

The original [C++ discovery annealer](h583_hall_annealer.cpp) is archived and reproducible by running the H583 verification workflow. The witness was discovered by a deterministic-seeded simulated-annealing owner-swap search starting at H582 (C++ experiment seed 58312313, discovered around move 24,562), scored by rank coverage, minimum menu size, and exact count of rainbow matchings; the committed witness and exhaustive verification are independent of whether that heuristic is reproduced. The counterexample is a **FOUR-seat Hall deficiency inside a FIVE-player deal**, genuinely different from H581's forced two-seat deficit and H582's invisible rank.

**Next test:** require the full family of all seat-subset doubled Hall inequalities (not merely global rank coverage), then seek an actual false positive of the Hall relaxation caused by forbidden within-seat rank pairings. Such a witness would prove that even strengthened Hall rank coverage is insufficient. Alternatively prove exact equivalence for original physical deals. Continue separate privately legal paired-seed FOUR/FIVE/SIX full-game work; championships FOUR H384, FIVE H398, SIX H196, untouched holdouts, THREE secondary. No pilot-score retroactive change.
