# H560: Every SIX-player standard initial deal is winnable with open hands

**Status: complete mathematical proof, constructive integer-flow algorithm, local independent checks.** 2026-12-11. This theorem is about the cheating/full-information existential game, **not** a legal private-hand protocol and **not** an estimated champion victory rate. FOUR and FIVE remain separate open questions.

## Theorem

Given the original deck containing exactly three copies of each rank 1 through 10, distributed arbitrarily among SIX players with exactly five cards each, there exists a sequence of exactly five six-card simultaneous rounds such that:

1. Every player plays exactly one card per round, exhausting their original hand.
2. Every rank appears at most once in each round.
3. In chronological round `g`, the ranks `2g-1` and `2g` both appear exactly once.

Consequently the standard consecutive-singleton count reaches 10, **for every one of the possible initial deals**. This is an absolute impossibility-of-impossible-deals result for SIX; no probabilistic assumptions are involved.

## Proof by integral network flow

Write the five adjacent rank pairs as `P_g = {2g-1, 2g}`, for `g=1,...,5`. Each pair contains **six physical cards**.

We first construct five *un-ordered* rows. At an intermediate stage let `t` be the number of rows still to construct and `h[i,r]` the number of rank-`r` cards remaining in the hand of player `i`. Maintain:

* **Player invariant:** each player has exactly `t` cards remaining.
* **Rank invariant:** each rank has `a_r = sum_i h[i,r] <= t` remaining.
* **Pair invariant:** each adjacent pair has `t <= b_g = a_(2g-1)+a_(2g) <= 2t` remaining.

These invariants hold initially at `t=5`: each player has 5 cards; each rank has 3; each pair has 6.

**Balanced-row lemma.** There is always an integral choice of exactly one remaining card per player satisfying simultaneously:

* For each rank `r`, the number of played copies is either `floor(a_r/t)` or `ceil(a_r/t)`. In particular this is zero or one.
* For each pair `g`, the number of played cards belonging to the pair is either `floor(b_g/t)` or `ceil(b_g/t)`. In particular this is one or two.

**Proof of lemma.** Build a directed network with layers `source -> player -> rank -> adjacent pair -> sink`. Every source-to-player edge is forced to carry one unit. A player-to-rank edge exists whenever they hold that rank and has unit capacity. Each rank-to-pair edge has integer lower and upper capacities `floor(a_r/t), ceil(a_r/t)`; each pair-to-sink edge similarly has capacities `floor(b_g/t), ceil(b_g/t)`. Require six units total.

A *fractional* feasible flow exists: send `h[i,r]/t` from player `i` through rank `r` to its pair. Every player sends exactly 1 because their hand has `t` cards; the rank and pair totals are exactly `a_r/t` and `b_g/t`. The unit player-to-rank capacity holds because `h[i,r] <= t`. All fractional totals fall between the integer floor and ceiling capacities.

The integral-flow theorem for networks with integer lower and upper bounds therefore guarantees an **integer** feasible flow. Its selected player-to-rank edges are the required actual cards. No multiplication, card cloning or information assumption is used. QED.

**Induction.** After playing the balanced row, each player has `t-1` cards. A rank cannot have more than `t-1` remaining: if it had `t`, the flow must have selected it once. Likewise, a pair whose remaining count was between `t` and `2t` loses an integer floor-or-ceiling share, leaving a count between `t-1` and `2(t-1)`. Thus all invariants are maintained, and the balanced-row lemma applies again until all five rows are constructed.

Every resulting row contains six cards, one from each player. Each of the five pairs appears **at least once** in each row and **at most twice**. Therefore exactly one pair is represented twice in each row (six cards divided among five pairs). Conversely, since each pair has six total cards across the five rows, that pair is represented twice in **exactly one** row. These repeated-pair rows form a bijection between the five pairs and the five rows.

In its special row, pair `P_g` contributes exactly two cards. Those cards must have **different ranks**, because every rank appears at most once per row. Thus the special row contains precisely one `2g-1` and one `2g`. Reorder the five rows so that the special pairs occur in the order `P_1, P_2, P_3, P_4, P_5`. Reordering preserves every player's one-card-per-row legality and all singleton properties.

Round `g` therefore contains singletons of both `2g-1` and `2g`. Induction on the public target shows that after round `g` the counter is at least `2g+1`. Other ranks that happened to count earlier only help. After round five the counter exceeds 10. **QED.**

This is also an application of the Nash-Williams equitable partition lemma for two laminar families: the player hands form one family; the rank sets nested inside adjacent-pair sets form the other. The flow construction above gives a fully explicit proof of the special case without requiring the reader to accept the more general theorem.

## Reproducible construction and independent checks

* [Integer lower-bound flow construction](h560_six_universal_flow.py): independently selects five fair rows, reorders them, and verifies physical-deck legality and final target 11. Uses standard-library Python only.
* Local precommit audit: **20,000 distinct original six-player deals**, each producing five legal full rows and a win (**100,000 constructed fair-row placements**).
* Separately implemented integer linear formulation with fixed pair-round singleton constraints: **6,000 additional original six-player deals** feasible on a different seed series. This numerical observation is a crosscheck, not part of the proof.
* An explicit reproducible first-deal witness is produced by running `python h560_six_universal_flow.py 1`.
* Independent repository tests and workflow should corroborate source behavior; do not conflate local verification with green workflow status until runs have completed.

## Scope and remaining conjectures

**Proved:** Every original **SIX** standard deal is open-hand winnable in five rounds, with every player playing once per round.

**Not proved:** Every original **FIVE** standard deal is winnable in six rounds, or every original **FOUR** standard deal is winnable in seven full rounds (8/8/7/7 cards, two surplus cards never played). The SIX proof does not transfer automatically because its critical arithmetic is `6 players = 5 rank-pair groups + 1` and `6 cards per pair = 5 rounds + 1`.

A simple valid FIVE obstruction to *this specific two-ranks-per-round format*, but not to eventual victory: if one player is dealt `[1,1,1,2,2,2]`, then ranks 1 and 2 cannot both appear in the same round. The extra sixth round allows a different schedule. Do not mistake this format obstruction for a counterexample to the FIVE universal-win conjecture.

**Research implication:** An omniscient SIX upper bound is now provably **100%** on all initial physical deals. The empirical H196 SIX win rate is limited by decentralized strategy, not by mathematically impossible initial deals. Hidden-hand communication after dealing remains forbidden in the real game.

## Related mathematical reference

The existence of fair partitions of a finite set across **two laminar families** is the Nash-Williams lemma, used in balanced/equitable bipartite edge coloring. See [Amin Bahmanian, *What Are Graph Amalgamations?*, Lemma 1.3](https://arxiv.org/abs/1710.03836). This work does **not** independently prove the open FOUR/FIVE conjectures.
