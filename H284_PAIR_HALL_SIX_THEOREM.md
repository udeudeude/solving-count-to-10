# H284: exact Hall reduction for six-player, five-round rank-pair calendars

**December 8, 2026. Mathematical equivalence, exact complete-deal search, and offline witness generation.** [Source](h284_pair_hall_six.py) · [independent skeptical tests](test_h284_pair_hall_six.py) · [frozen four-cohort workflow](.github/workflows/h284-pair-hall-six.yml).

**Do not confuse this with a winning privately executable strategy.** The search sees **all six private hands after dealing**. Players may not communicate after dealing and no legal live policy has been discovered or improved by H284. FOUR H262, FIVE H216, SIX H196 remain current champion strategies.

## The new exact reduction (proved)

For SIX STANDARD, 30 cards are held in six five-card hands. Ask whether one can construct a physical five-round schedule with one card from every seat each round that plays **exactly one 1 and exactly one 2 in round 1; exactly one 3 and exactly one 4 in round 2; ... exactly one 9 and exactly one 10 in round 5**. Cards of other ranks may collide in rounds where they are not the current target. This schedule guarantees winning on or before round 5 when replayed in the actual original game.

A **representative selection** appoints one physical copy of each rank to its prescribed round. In each of the five rank-pairs, the two representative copies must belong to **different seats**, since no seat can play two cards simultaneously. There are at most 3 choices of seat for each rank and thus at most **9^5 = 59,049** representative seat selections across the five pairs. If two rank targets cannot be represented by distinct seats at some pair, the timetable is infeasible immediately.

After fixing a representative selection, each seat has a set of vacant round-slots and an equally sized multiset of residual cards. A residual card of rank r can be assigned to **every vacant round except the designated round of its rank-pair**, because playing an additional copy of r in the designated round would destroy the unique target. This is a per-seat bipartite matching problem.

**Hall-criterion lemma:** The residual cards of a seat can fill its vacant rounds if and only if either no cards remain, or **it is NOT the case that every residual card forbids one and the same still-vacant round**. Proof: let m be the number of remaining cards and remaining slots. Every card has at least m-1 permissible slots, since each forbids at most one. Every nonempty subset of at most m-1 cards therefore has at least m-1 available neighbors, satisfying Hall's inequality. For the full set of m cards, Hall fails precisely when all cards forbid the same still-open slot, leaving only m-1 permissible neighbors. QED. This includes m=1 and repeated card values.

Since every residual card of a given pair forbids the same round, the criterion is a simple **integer equality**: for some open round j, the number of originally held cards belonging to rank-pair j must equal the total number of residual cards. If so, the selection fails; otherwise a matching certainly exists.

**Corollary:** Enumerating all distinct-seat rank representatives, testing this local equality for all six seats, and separately constructing the six residual matchings is a complete exact decision algorithm for the prescribed five-round SIX timetable. No integer optimizer, incomplete heuristic, or timeout-based infeasibility judgment is involved. Each positive result is an explicit five-round original-deck physical winner, and each negative result exhausts the possible rank representative appointments for that deal. This does **not** establish that the algorithm always returns positive on every possible deal.

## Unexpected counterexample to balancing rank nominations

One might conjecture that each SIX player needs to be publicly assigned at most two target ranks, since ten targets divided among six players averages 1.67. **False, even for a perfectly feasible schedule.** Consider this original 30-card deal:

| Seat | Five original cards |
|---|---|
| 0 | 2,1,1,1,3 |
| 1 | 3,3,6,6,6 |
| 2 | 7,7,7,8,8 |
| 3 | 8,5,5,5,10 |
| 4 | 10,10,9,9,9 |
| 5 | 4,4,4,2,2 |

Seat 3 **must** provide target 5 in round 3 (it has all three copies of 5). Seat 2 must provide target 7 in round 4 (all three 7s), so target 8 in that round must come from seat 3 (the only other holder of 8). Seat 4 must provide target 9 in round 5 (all three 9s), so target 10 must likewise come from seat 3 (only other holder of 10). Therefore seat 3 is forced to serve **three** target appointments, contradicting the two-per-seat constraint. Yet the exact solver constructs a physical five-round winner:

| Seat | Round 1 | Round 2 | Round 3 | Round 4 | Round 5 |
|---|---:|---:|---:|---:|---:|
| 0 | 1 | 3 | 1 | 1 | 2 |
| 1 | 6 | 6 | 6 | 3 | 3 |
| 2 | 8 | 8 | 7 | 7 | 7 |
| 3 | 5 | 5 | 5 | 8 | 10 |
| 4 | 9 | 9 | 10 | 10 | 9 |
| 5 | 2 | 4 | 2 | 4 | 4 |

This rules out a tempting simplified Hall/maximum-flow strategy imposing homogeneous nomination loads. In a real legal policy the seats cannot inspect these other hands to decide such appointments.

## Testable conjectures and evidence discipline

- **Proved:** The complete exact Hall reduction, finite search bound, and explicit high-congestion counterexample.
- **Local exploratory observations:** Independent pure-Python programs found a certificate in 100,000 uniformly shuffled and 100,000 rank-clustered original SIX hands, plus 40,000 prototype examples with separate seed sets. These are exploratory, not an independent holdout. They did **not** prove universal feasibility.
- **Frozen new exact original-deck cohorts:** Four disjoint blocks, **20,000** SIX deals each, with seeds uniform_a 2026840000, uniform_b 2026940000, cluster_a 2026850000, cluster_b 2026950000. [Workflow](.github/workflows/h284-pair-hall-six.yml). Two independently seeded uniform shuffles and two independently seeded rank-triple clusters. Original deal sizes and card multiplicities are checked for every case. The skeptical test independently brute-forces Hall's condition, compares it with actual augmenting-path completion for *all* representatives on sampled source deals, and replays 1,000 concrete certificates through the original game engine and independent replay. Results must not be claimed as passing until GitHub Actions reports success.
- **Open:** Does **every** SIX deal admit the fixed pair timetable? This theorem supplies a small, exact decision procedure to search for a counterexample, but its many positive observed instances do not prove the universal claim. FOUR and FIVE have already known real counterexamples to the same rigid timetable, such as a single seat holding three 1s and three 2s.

### Next strategic step

Avoid optimizing an omniscient oracle as though it were a legal strategy. Design a lawful **public temporal coordination signal** using only each player's own hand and attributable past plays, with no discussion or revealed hands; compare actual victories against H262, H216, and H196 separately using new source-pinned paired seeds. If the opening changes, recompute its own original-deck Bayesian posterior; hold independently untouched blocks for credible promotions.

No three-player two-card research in this study. The broader pilot is evaluated by actual independent champion improvements and new mathematical conclusions, not experimental throughput.
