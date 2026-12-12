# H582: A rank can be globally unclaimable even when all five players have rich local options

**December 12, 2026.** This is original FIVE STANDARD, one card per player per round. It advances the H581 negative controls for H580's three-rank-window certificate, not actual private-hand strategy success. Source: [h582_rank_invisibility.py](h582_rank_invisibility.py), [skeptical tests](test_h582_rank_invisibility.py), [independent literal physical census](h582_physical_census.cpp).

## New constructive theorem (negative control)

Every hand in this exact physical 30-card deal has **at least THREE** valid distinct-rank counting-reservation pairs, and some have fifteen. Yet rank **7** appears in THREE different players' hands and in **ZERO** of the locally valid reservation pairs. Therefore **NO global ten-rank reservation using the H580 cap-three condition exists**. Unlike H581's previous pair of seats each forced to its sole pair, here *no seat has a forced pair at all*.

| Seat | Original hand | Number of eligible pairs | Ranks appearing in eligible pairs |
|---|---|---:|---|
| 0 | 4,4,5,6,6,7 | 3 | 4,5,6 |
| 1 | 2,3,4,5,8,10 | 15 | 2,3,4,5,8,10 |
| 2 | 1,3,5,6,8,9 | 15 | 1,3,5,6,8,9 |
| 3 | 7,8,9,9,10,10 | 3 | 8,9,10 |
| 4 | 1,1,2,2,3,7 | 3 | 1,2,3 |

Proof: Enumerate each seat's at most 15 distinct-rank pairs, subtract one card of each chosen rank, and test all eight three-consecutive-rank windows. The resulting permitted-rank union is exactly {1,2,3,4,5,6,8,9,10}, excluding 7. Because a valid global representative assignment must reserve rank 7 from one of its three owners, no such assignment can exist. The independent bitmask dynamic program agrees with H580's original constraint solver on the witness and 150 fresh original FIVE deals. This is a complete, finite and easily checkable proof **of failure of a sufficient certificate**, not a loss in the actual game.

## It is nevertheless a real six-round winner

An independent search over balanced rank owners and chronological cut patterns produced this full-information schedule. Entries are original physically held cards, played simultaneously:

| Round | Seat 0 | Seat 1 | Seat 2 | Seat 3 | Seat 4 | Counting target afterward |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 4 | 3 | 1 | 7 | 2 | 5 |
| 2 | 5 | 2 | 5 | 9 | 1 | 5 |
| 3 | 6 | 4 | 6 | 9 | 3 | 5 |
| 4 | 4 | 10 | 8 | 10 | 1 | 5 |
| 5 | 6 | 5 | 3 | 8 | 7 | 9 |
| 6 | 7 | 8 | 9 | 10 | 2 | 11 |

The target progresses 1 -> 5 -> 5 -> 5 -> 5 -> 9 -> 11. A Python physical replay has checked each card against its actual owner. Canonical `game.play` is independently checked in the skeptical test and must be verified by remote workflow before claiming CI success. A fifth-round four-rank numerical cascade (5,6,7,8) is one concrete route around the locally invisible representative.

## Second new result: exact physical-card census, independently implemented

There are 4,455 valid numerical six-card profiles. Weight each profile by the number of distinct six-card selections from the 30-card deck, equal to the product of binomial(3, multiplicity) over represented ranks. This exactly sums to **593,775 = binomial(30,6)**. For rank r, count physical six-card hands that contain r, possess at least one H580-admissible local pair, but have *no admissible pair containing r*:

| Rank | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Invisible yet locally feasible | 2,520 | 2,160 | 1,800 | 1,800 | 1,800 | 1,800 | 1,800 | 1,800 | 2,160 | 2,520 |
| All local pairs impossible | 83 | 165 | 247 | 247 | 247 | 247 | 247 | 247 | 165 | 83 |

Each rank occurs in **297,765/593,775** physical hands. A completely separate C++ program enumerated all 593,775 physical selections directly rather than relying on profile weights and reproduced EVERY entry, exact integers. For interior rank 7, conditional on its presence and the hand having some valid pair, the probability that rank 7 is unclaimable is **1,800 / (297,765 - 247) ≈ 0.605%**. This is a *one-hand diagnostic*, not the probability of any five-player game losing or even failing H580.

**Implication:** Local feasibility, menu abundance, and even distributing all copies of a rank across different owners do not guarantee global representative availability. The meaningful certificate search is a coupled rank-cover problem; future probes should distinguish (a) locally infeasible hands, (b) missing-rank unions, and (c) higher-order rainbow-matching obstructions with every rank individually coverable. The stronger, unrestricted H579 mechanism handles this witness. Universal open-hand solvability for FOUR/FIVE remains open, SIX previously proved; existing legal hidden-hand champions FOUR H384, FIVE H398, SIX H196 unchanged. No virgin holdouts were used.

## Provenance and status

The witness was discovered in an exploratory exchange-based local search of 120,000 proposed card swaps across 20 restarts, starting from H581's prior physical witness on alternating restarts (seed 582002). This is a **targeted adversarial discovery** and supplies no frequency estimates. The result does not rely on the randomness: the archived hand, complete pair menus, rank obstruction, exact census, and valid winning row schedule are fully deterministic. The two physical-census implementations and Python replay passed locally. Independent GitHub original-engine checks require checking the run's final outcome before labeling them passed.
