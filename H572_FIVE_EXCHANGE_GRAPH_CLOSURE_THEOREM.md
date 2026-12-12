# H572: Hall exchange-graph closure and three new guaranteed FIVE-winning families

**December 12, 2026. Mathematical full-information theorem, not a hidden-hand playing strategy.** This extends [H571's star-of-swaps theorem](H571_FIVE_STAR_SWAP_CLOSURE_THEOREM.md) from a single center to an arbitrary graph with at most four card-exchange edges, each using a different simultaneous round. FOUR and general FIVE remain unproved universal; SIX is independently universal by H560.

## Stronger graph theorem

Start from **any** five-seat pure-monopoly initial deal: each seat initially holds precisely three copies each of two exclusive numerical ranks, and all ten ranks occur in exactly one original seat. Select any graph of **at most four pairwise card-exchange edges** among the five seats. On each edge select one physical card from each endpoint and exchange their owners. A player may participate in multiple edges but must use different physical cards, selecting at most **two copies of either of its own original rank types** over all edges.

**Theorem:** For every selection satisfying these conditions, the exchanged initial deal admits an open-hands **six-round collision-free win** under the original FIVE STANDARD rules. The graph can be a star, a path, a cycle, two independent edges, a triangle plus a pendant, or even repeated edges, provided the per-rank copy limitations hold.

### Proof

Use H569's interval-stabbing argument to choose six chronological counting times t(r) with t(a) != t(b) for each original seat's two ranks a and b, and nondecreasing t(r) as the numerical rank increases.

For each proposed edge e=(u,v), let x be the card u will send to v, y the card v will send to u; write x' and y' for the other original numerical ranks at those seats. The original round that plays x at u and y at v must avoid only **two times**, t(x') and t(y'), because in those rounds one of the endpoints is obliged to count its other rank. At least **four of the six available rows** are therefore admissible for every edge.

There are at most four edges. For any q edges, the union of their allowed-row sets contains at least four rows, hence at least q. **Hall's marriage theorem** gives a distinct admissible row for each edge.

Begin with the counting reservations (one designated copy of every rank in its counting round). For each edge, reserve its two original-endpoint selected cards in its distinct admissible row. Nothing conflicts with another rank's counting reservation because the two forbidden times were excluded; nothing conflicts with another edge at a shared player because rows are distinct. Every original numerical rank is reserved at most twice for exchanges plus once for its counting singleton, exactly within the original stock of three copies. Fill all remaining row positions from the unreserved cards. Every original row is collision-free because only one seat originally owns each numerical rank; all designated ranks are played at their prescribed counting times, so this is a winning six-round original schedule.

Lastly swap the two endpoint actions in each edge's assigned row. The resulting round-by-round plans use exactly the new physical hands. The numerical rank multiset in each round is unchanged, so all six public singleton sets and hence the successful count are unchanged. **QED.**

This proof does not require the edge graph to be a star or even simple; the essential restrictions are at most four exchanges and at most two selected copies of each original numerical rank in every seat. It does not prove that arbitrary graph modifications or additional swaps preserve success.

## Three new disjoint families, counted exactly

Restrict the theorem to three regular graph motifs, each exchanging **one of each original rank** at every degree-two vertex and one arbitrarily chosen rank at every degree-one vertex. These produce hand-multiplicity patterns not present in the earlier H570/H571 classes.

| Graph of exchanges | New final profiles | Numerical rank-hand matrices | Physical deals |
|---|---|---:|---:|
| Triangle on 3 seats | Three (2,2,1,1), two (3,3) | 9,072,000 | 6,613,488,000 |
| Path through 4 seats | Two (2,2,1,1), two (3,2,1), one (3,3) | 108,864,000 | 79,361,856,000 |
| Cycle through 4 seats | Four (2,2,1,1), one (3,3) | 27,216,000 | 178,564,176,000 |
| **New H572 subset** | | **145,152,000** | **264,539,520,000** |

Count carefully: pure-monopoly parent numerical rank-hand matrices number 945 × 5! = 113,400. The triangle has C(5,3)=10 vertex selections, with 2^3 ways of allocating each affected seat's two ranks to its two incident edges. The four-seat path has C(5,4)×(4!/2)=60 undirected labeled paths and 2^4 choices of outgoing original ranks (one of two choices at each endpoint, and a permutation of two ranks at each internal seat). The four-cycle has C(5,4)×((4-1)!/2)=15 undirected labeled cycles and 2^4 rank choices. Therefore the row counts of distinct rank-hand matrices are respectively 113400×10×8, 113400×60×16 and 113400×15×16.

Every original rank sent along an edge is split **2+1 between two uniquely identifiable seats**, with three choices for which one of its three physically distinguishable copies travels. The triangle and path have SIX such numerical ranks and thus physical multiplier 3^6=729; the cycle has EIGHT and multiplier 3^8=6561. There are no duplicate descriptions: every moved seat's original rank types are exactly the ones still present **twice** or **three times** in that seat; every received foreign rank is a singleton, and its original majority seat is identifiable. These original ranks and final singleton destinations reconstruct the unique graph and its exchange orientation.

The new classes are disjoint from the earlier classes because of their **two, three or four final seats of profile (2,2,1,1)**. H570 has no such seats; H571 has at most one. Triangle/path/cycle distinguish one another by their number of such seats. Thus the counts can legitimately be added.

**Exact cumulative certified physical-five-player deals:**

    H570 proved (one-row permutation):         45,943,443,000
    H571 new (star exchanges):               215,305,776,000
    H572 new (triangle/path/cycle graphs):   264,539,520,000
    TOTAL disjoint physical initial deals:  525,788,739,000

For all 30 physically distinguishable cards uniformly dealt six per labeled seat, the denominator is 30!/(6!)^5 = 1,370,874,167,589,326,400. The **exact fraction certified to be open-hands winnable** is

    525788739000 / (30!/(6!)^5)
      = 4636585 / 12088837456696
      = 0.0000003835426703857...  (approximately one in 2,607,272)

The new graph result **doubles** the cumulative H570+H571 certified count. Nevertheless, the covered fraction is tiny compared with all initial deals and says nothing about whether general FIVE deals have an impossible example.

## Skeptical verification and reproducibility

[Source](h572_five_exchange_graph_closure.py) uses an independently implemented edge-list allocator to find Hall-compatible distinct rows, build every physical stock placement, exchange exact card ownership and verify all per-round numerical multisets, followed by a full chronological count. It locally checked **11,340** winning certificates spanning all 945 possible original numerical rank pairings with 4 fresh randomized graphs per motif (3 motifs).

[Independent skeptical tests](test_h572_five_exchange_graph_closure.py) exhaustively enumerate **all 1,280 distinct final rank-hand matrices of the three graph families from a single worst-case adjacent-pair parent** (80 triangle, 960 path, 240 cycle), verify that none duplicates, and replay every certificate through the FIVE one-card original game engine with publicly attributable plays. A fourth test examines a general triangle-plus-pendant graph with a degree-three vertex and rejects the forbidden triple-copy source selection. The initial four local tests passed against a loop-equivalent copy of the original single-card game; the additional fifth, independently reconstructed five-edge Hall-obstruction test also passed in the [latest two-job GitHub canonical-original-engine and source verification (both SUCCESS)](https://github.com/udeudeude/solving-count-to-10/actions/runs/48941779859). [Independent GitHub Actions source and canonical-game verifier](https://github.com/udeudeude/solving-count-to-10/actions/workflows/h572-five-exchange-graphs.yml) audits both on the repository.

There is no need for random six-round strategy success estimates to validate this result; its existence claim has a finite constructive proof and each described ownership class is counted exactly.

## Skeptical sharpness witness: why five independent exchange rows are harder

The four-edge threshold is **not** merely a loose abstract warning. Consider the pure-monopoly FIVE parent with hands

    seat0: 111444
    seat1: 222555
    seat2: 333666
    seat3: 777888
    seat4: 999(10)(10)(10)

Choose the five chronological rank cuts **3, 6, 7, 8, 9**, so ranks 1,2,3 must be counted in row 1 and ranks 4,5,6 in row 2. Consider these **five physical card swaps**, shown as (first seat/source rank) <-> (second seat/source rank):

    seat0:4 <-> seat1:2
    seat0:4 <-> seat2:3
    seat1:5 <-> seat0:1
    seat1:5 <-> seat2:3
    seat2:6 <-> seat0:1

Each seat selects at most two physical copies of each original rank, so the material-stock constraint is respected. For every edge, the source selected at the high-rank seat must avoid **row 1** (when that seat counts its other original low rank) and the low-rank seat source must avoid **row 2** (when that seat counts its other high rank). Consequently **every one of the five edges has exactly the same allowed rows {3,4,5,6}**. Five exchanges cannot be assigned distinct rows from that four-element union; Hall's condition fails. All five edges use only seats0,1,2, so two disjoint exchanges cannot be merged into one row either.

This proves the limitation of **this fixed counting-time, one-exchange-per-row preservation certificate** at five edges. It does **not** prove that the final redistributed deal cannot win under a different chronological schedule. Investigating whether a different rank-cut selection can restore a six-round winner is a separate open problem.

## Research interpretation

This is a temporal matching theorem, a connection to **school timetabling**: each exchange edge needs an appointment slot, and has at most two forbidden times. Four requests can never collide fatally among six slots. The non-obvious payoff is a mathematical operation that *transports* a known winning schedule across different initial deals without changing any public rank event.

The next substantial challenge is to identify which exchange graphs with **five or more edges** can always be timetabled and whether a chain of guaranteed exchanges can connect the pure-monopoly family to an appreciable fraction of ordinary FIVE deals. Do **not** presume Hall applies verbatim when there are five edges, since five sets each with only four allowed times can lack distinct representatives. Test additional shared-row or exchange-cycle constructions where this sufficient argument fails, and pursue the separate FOUR case with unequal 8/8/7/7 hands and two permanently unused cards.

These are **open-hand existential certificates** only. They cannot inform a live private-hand choice without a legal public-history policy. Qualified FOUR H384, FIVE H398, SIX H196 champions remain unchanged. No untouched champion holdouts were consumed. The three-player variant was not optimized.
