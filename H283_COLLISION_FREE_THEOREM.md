# H283: all 4-, 5-, and 6-player deals admit collision-free complete calendars

**8 December 2026. Universal constructive theorem and retrospective physical experiment. Not a legal live policy or champion.** See [algorithm](h283_collision_free_schedule.py), [independent skeptical tests](test_h283_collision_free_schedule.py), and [independent GitHub workflow](.github/workflows/h283-collision-free.yml).

## Exact universal theorem

Every legal original thirty-card STANDARD FOUR (8,8,7,7), FIVE (6 each), or SIX (5 each) deal has an ordering of **every single physical card** satisfying all of the following:

1. Every active seat plays exactly one of its own cards in each round, including the unequal final FOUR round.
2. **No two simultaneous plays share any rank in any round**.
3. Exactly one rank 1 is played in the first round, so rank 1 immediately counts.

This is an *omniscient physical schedule*. Constructing it requires examining all original private hands and therefore **violates the legal informational restrictions if attempted as a live team strategy**. No winning game is guaranteed; a rank can be used before its time and leave no later copy when needed.

### Proof

Let n=5 or6, d=30/n (6 or5). Make a bipartite multigraph between n seats and the ten rank vertices. A card is an edge. Each seat has degree d and every rank has degree 3, at most d. Add 10-n *fictional seats*, each with d fictitious edges, filling each rank vertex's degree to d. This is always possible because the total missing degree is (10-n)d. The result is a **d-regular bipartite multigraph with ten vertices on each side**.

Such a multigraph decomposes into d perfect matchings (König's edge-coloring theorem). Discard the fictitious edges; every remaining matching contains exactly one card from every real seat and at most one card of any rank. The matchings consume every physical card exactly once.

For n=4, first reserve one card from each of the long seats 0 and1, of **distinct ranks other than 1**. Each long hand has eight cards, with at most three copies of any rank, so such a distinct selection always exists. After reserving, all four real seats have seven cards. Construct seven matchings exactly as above with d=7, and play the reserved two distinct cards in the eighth round, when short seats are empty.

To force rank1 in round one, choose any real rank1 edge (none was reserved). Every edge in a regular bipartite multigraph belongs to a perfect matching, so choose a perfect matching containing that edge first and decompose the regular residual graph into the remaining matchings. It contains exactly one rank1, as required. QED.

The implementation explicitly regularizes integer edge multiplicities, computes a pinned rank1 perfect matching by augmenting paths, checks degree regularity after **every** round, and verifies each original seat's complete physical hand. Unlike the H281 fixed rank-pair timetable, this theorem **does not constrain which later round must count each future rank**.

## Six independent exploratory cohorts: timing is vital

A deliberately weaker omniscient experiment first constructs **one deterministic collision-free factorization** per deal and then tests every possible permutation of its first seven rounds (FOUR), six (FIVE), or five (SIX). FOUR's final two-seat round is kept eighth. This changes only the global order of the same collision-free simultaneous plays, not any per-seat allocation.

Local prototype and independently reproduced original-engine GitHub Actions on two 1,000-deal blocks per player count, all seven jobs passing ([verified workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/48095906371)):

| Players | Block A physical victories | Block B physical victories | Pooled |
|---|---:|---:|---:|
| FOUR | 379 / 1,000 | 357 / 1,000 | **736 / 2,000 (36.8%)** |
| FIVE | 504 / 1,000 | 494 / 1,000 | **998 / 2,000 (49.9%)** |
| SIX | 885 / 1,000 | 892 / 1,000 | **1,777 / 2,000 (88.85%)** |

The six blocks are fixed in source at starts 2026683300/2026684300 FOUR, 2026783300/2026784300 FIVE, 2026883300/2026884300 SIX. All six original replay jobs and independent skeptical tests have now passed; [raw cohort evidence](H283_RAW_COHORTS.json) and [completed result report](H283_COMPLETED_RESULTS.md) are archived. This is **not a paired trial of playable strategies** and cannot promote a champion: the hypothetical calendar chooser sees the entire secret deal.

An instructive actual six-player seed is **2026883300**: the rank-collision-free initial matching calendar does not win **under any of its 120 round permutations**. This does not prove the deal itself unwinnable or even that no other collision-free calendar wins. All 1,440 previously tested deals had other centralized winning schedules in H279/H280.

## Unorthodox hypotheses and next experiment

**Proved:** A collision-free entire thirty-card calendar with immediate rank1 progress always exists for each of FOUR/FIVE/SIX.

**Observed, not proved:** An arbitrary matching decomposition plus global calendar permutation is often enough to win SIX (about 89% of 2,000 locally inspected deals); that success is much smaller in FOUR and FIVE. Temporal global assignment appears crucial.

**Open:** Whether SIX's H281 five-round consecutive-rank-pair schedule is universally feasible. A balanced bipartite edge-coloring can control rank collisions but does not itself ensure each prescribed pair supplies one of *each* rank at its appointed round. Do not claim the stronger conjecture is proved.

**Live strategic follow-up:** Test a public predeal time-slot protocol that depends only on seat, own hand and attributable previous moves, then rebuild its exact original-deck posterior. Evaluate independent complete-game paired wins, not this omniscient upper-bound experiment.

Relevant mathematics: König's edge coloring; D. de Werra, Equitable colorations of graphs (1971), https://www.numdam.org/item/M2AN_1971__5_3_3_0/ . No three-player work. Champions **FOUR H262, FIVE H216, SIX H196** unchanged.
