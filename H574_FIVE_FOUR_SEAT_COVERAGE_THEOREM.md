# H574: FOUR-seat rank-time coverage guarantees five-swap FIVE wins, +51.426 trillion physical deals

**December 12, 2026.** Rigorous full-information/oracle **FIVE-player STANDARD theorem**, not a legal private-hand team strategy, not an empirical private-policy victory rate, and not universal proof for arbitrary FIVE or FOUR deals. Builds directly on [H569 numerical-monopoly interval transversal](H569_FIVE_PURE_MONOPOLY_INTERVAL_TRANSVERSAL_THEOREM.md), [H572 four-swap theorem](H572_FIVE_EXCHANGE_GRAPH_CLOSURE_THEOREM.md) and [H573 five-all-seat theorem](H573_FIVE_ODD_CYCLE_EXCHANGE_THEOREM.md).

## The new general theorem: all five seats need NOT contribute both numerical types

Start from ANY pure numerical-monopoly FIVE original hand structure: five seats, each with three copies of each of its two exclusive distinct ranks, ten total ranks. Propose exactly five simultaneous one-card pairwise *ownership exchanges* between two seats per exchange (ten selected outgoing physical cards in total). Repeated seat pairs are permitted. Require:

1. Each seat can send only original physical cards actually in its parent hand, no original rank selected more than twice by its owner (the third copy is reserved for the guaranteed counted singleton).
2. At least **FOUR of the five original seats send at least one card of EACH of their two original numerical rank types** among the proposed five exchanges.

**Theorem:** Every resulting redistribution of the original physical cards admits a collision-free, legal six-row FIVE STANDARD victory with full information. This strictly extends the five-all-seat H573 case and covers graphs with a degree-one leaf and a degree-three hub, as well as many other five-exchange patterns. It does NOT establish a playable team policy because a real player cannot observe all opponents' private hands after dealing.

### Proof

H569 supplies five distinct integer rank-gap boundaries that separate the two ranks owned by each original pure-monopoly player. The resulting monotone counting time `t(r)`, for ranks 1..10, attains ALL six row indices 0..5. Each original seat's two ranks get different designated counting rows. For an exchange edge sending original rank x from seat u and original rank y from seat v, the two endpoint cards can appear together in any row except the counting time of the *other* original rank at u and the *other* original rank at v. Every edge thus permits at least four of the six rounds.

H573 proves a sharp five-request Hall lemma: five allowed-time sets of size >=4 in a six-row universe have distinct representatives if and only if the union of all five sets contains at least five rows. The ONLY failure is five identical four-element sets, all excluding a single common pair of rows {p,q}.

Now use the four fully represented original seats. **All eight original ranks from those four seats occur as forbidden rank-counting times**: each player sends both original types, so the other-rank counting time is forbidden on at least one of its exchange edges. Eight original ranks span **at least FOUR DISTINCT counting rows**, because the ten original ranks span all SIX rows, and removing the other seat's two ranks can remove at most two distinct row indices. Therefore the five exchange edges collectively forbid at least four different row indices. This contradicts a putative Hall failure requiring a single shared forbidden pair {p,q}. Consequently there is an injective assignment of five swaps to five permissible rows.

Reserve every numerical rank once in its original chronological counted row, plus each original selected physical card in its assigned exchange row; this is feasible because each original rank has exactly three physical copies and at most two were selected for exchange. Complete each original seat's six-row hand with its remaining cards. There are no duplicated ranks within any row because each rank initially has a single owner. This gives a valid all-original-cards-playing six-row winner. In each of the five selected rows swap the played actions at the two endpoints. Their hands then match the redistributed ownership, while every **numerical row multiset is identical to the previous winner**. Thus the new hands also win in no more than six legal rounds. **QED.**

**Stronger than a parity or graph-shape claim:** The theorem depends solely on the stock restriction and which participants contribute both original numerical types. There is no assumption that the exchange graph contains a triangle, or that an odd number of edges meet each player. The known H572 five-swap Hall counterexample involves only three participating seats and therefore does not contradict this result.

## Two NEW disjoint exact original-deal subclasses

To count an identifiable fraction of the class without overcounting, take **simple** undirected five-edge seat graphs with degree multiset (3,2,2,2,1): the three degree-two seats send one card of each original rank, the degree-three seat sends two of one original rank and one of the other, and the degree-one leaf sends either rank. All four non-leaf seats meet the theorem. The two distinct graph topologies are:

1. **Four-cycle plus pendant:** A four-seat cycle with the fifth seat as a leaf attached to any one cycle vertex. There are C(5,4) x 3 x 4 = **60** labeled graphs.
2. **Triangle plus two-edge tail:** A three-seat triangle with the other two seats forming a path of length two attached to any triangle vertex. There are C(5,3) x 3 x 2 = **60** labeled graphs.

For EVERY fixed graph there are **96** rank-source assignments: choose which original rank the degree-three seat sends twice (2) and the pair of edges carrying it (C(3,2)=3); orient one-of-each original rank along the two edges at each of the three degree-two seats (2^3), and choose either source rank at the leaf (2). Thus 2 x 3 x 2^3 x 2 = 96.

There are 945 x 5! = 113,400 labeled original pure-monopoly rank-hand parents. One original rank at the degree-three center now has physical ownership distribution **(1,1,1)** across three *distinct* seats, creating 3! = 6 possible exact-copy ownership assignments. Eight other original ranks are distributed (2,1), contributing **3^8** assignments. The leaf's unselected original rank remains fully owned by the leaf, contributing one. Therefore each final numerical rank-hand matrix represents precisely **6 x 3^8 = 39,366** distinguishable-card original deals. DO NOT multiply by (3!)^10; that would count copies that have identical owners as different hand partitions.

| Disjoint H574 graph motif | New rank-hand matrices | New original physical deals |
|---|---:|---:|
| Four-cycle plus pendant | **653,184,000** | **25,713,241,344,000** |
| Triangle plus two-edge tail | **653,184,000** | **25,713,241,344,000** |
| **New H574 total** | **1,306,368,000** | **51,426,482,688,000** |
| H570 through H573 previously certified | | 3,632,805,401,400 |
| **Cumulative FIVE certified physical deals** | | **55,059,288,089,400** |

### Skeptical uniqueness and disjointness argument

The final hands have precisely one player with numerical multiplicities **(2,1,1,1,1)** (degree-three seat), three with **(2,2,1,1)** (degree-two seats), and one with **(3,2,1)** (leaf).

These are uniquely invertible, despite the degree-three center having a nonmajority original rank: among ten ranks, exactly ONE is distributed (1,1,1), and only the degree-three center can be its original owner. The remaining nine ranks have unique original majority owners with multiplicity two or three, reconstructing the full pure-monopoly parent. Each (2,1) split rank's source-to-singleton movement is thereby determined; the (1,1,1) rank's source is the identified degree-three center and its two singleton destination seats are also known. The movement arrows reconstruct the exchange multigraph and which original rank traveled on each edge. Thus no two choices of parent graph, source orientations, or topology produce the same final rank-hand matrix. The two graph topologies are disjoint under reconstruction.

Earlier H570/H571/H572/H573 certified subclasses have different combinations of full-seat numerical multiplicity profiles. In particular, H573 had all five seats (2,2,1,1), whereas H574 has one (2,1,1,1,1), three (2,2,1,1), one (3,2,1). H571's three-swap star can have a (2,1,1,1,1) center but has three (3,2,1) leaves and one untouched (3,3), not H574's profile. The new classes are therefore **disjoint from all previously counted cases**.

The exact uniform-original-shuffle sample-space size is `30!/(6!)^5 = 1,370,874,167,589,326,400`, so the new cumulative **lower bound on the proportion of original physical FIVE deals that are winnable with open hands** is

    55,059,288,089,400 / [30!/(6!)^5]
      = 9,908,809 / 246,710,968,504
      = 0.000040163633826597965...

That is approximately **one original FIVE deal in 24,898**, or **0.004016%** of all uniformly shuffled deals. This is **15.16 times** the previous cumulative H573 lower bound, but still FAR from universal FIVE solvability. Nothing here proves the other 99.996% impossible.

## Reproducibility and independent checks

* [H574 full-information constructive source](h574_four_seat_exchange_coverage.py) independently enforces all original-copy stocks, reserves original counting rows, matches exchange appointments to separate rows and checks both before- and after-exchange numerical row multisets, every original hand, and final target 11.
* [H574 independent original-engine skeptic](test_h574_four_seat_exchange_coverage.py) physically replays ALL **11,520** distinct final numerical rank-hand configurations from the adversarial adjacent-pair pure-monopoly parent against the repository's UNMODIFIED `game.play` with one card per seat and six full rounds, plus **2,500 new random-parent** winners. It rejects H572's known insufficient-coverage five-swap case and checks copy-level physical multiplicities and exact rational probabilities.
* An additional independent standalone program generated all **120** labeled graphs, all **96** source-rank assignments per graph, verified the **11,520/11,520** unique winning final hands and their expected seat profiles from the adjacent-pair parent, plus **12,000** random other-parent winning schedules. That code's constructor is independent of the repository H574 source. These are corroborating tests, not the reason a universal class theorem holds.
* [H574 two-job independent GitHub Actions verifier](https://github.com/udeudeude/solving-count-to-10/actions/workflows/h574-five-coverage.yml) separately runs the source census/physical constructions and canonical game skeptical tests; check actual job status before calling the remote verification finished.

## Remaining questions and direction

This is proof of a much larger **FIVE SUBCLASS** with ideal coordination, not a legal playable private-information strategy and not proof that every FIVE original deal is winnable. The SIX variant already has a separate universal full-information theorem (H560). FOUR unequal 8/8/7/7 universal open-hand winnability remains open.

**Next:** Classify degree-(3,2,2,2,1) five-swap **multigraphs** with parallel edges; try six or more exchanges by assigning vertex-disjoint pairs to the SAME row; avoid double-counting cases with repeated rank imports (which can defeat unique inversion). More ambitious, find a guaranteed general transformation from arbitrary random FIVE hands to a solvable pure-monopoly seed. For playable strategies, only legal own-hand and public attributable histories are allowed: no postdeal communication, no hidden-hand information leak, no untouched champion holdout use. The qualified legal full-game champions remain FOUR H384, FIVE H398, SIX H196. Historical Dec2-8 pilot scoring stays tied to contemporaneous outcomes.
