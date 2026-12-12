# H577: EIGHT reciprocal exchanges always preserve a FIVE-player open-hand win

**December 12, 2026. Complete mathematical theorem, independently checked exact graph-polynomial coefficients, exhaustive corrected inverse-origin census.** Applies exclusively to FIVE-player STANDARD, one card per player per round, six legal rounds, all 30 original physical cards. It is a **full-information existence theorem**: it neither suggests communication after dealing nor constitutes a legally playable private-hand strategy. FOUR/FIVE unrestricted universal winnability is still OPEN; SIX H560 is proved universally open-hand winnable.

## Theorem: eight simultaneous scheduled owner swaps, even when a seat sends four cards

Begin with ANY five-player pure numerical-monopoly deal: each of five labeled seats has all three copies of two exclusively owned ranks, and each rank 1..10 belongs to exactly one seat.

Choose **any simple eight-edge graph** G on the five seats (eight distinct reciprocal exchange pairs; these are precisely K5 with two distinct edges deleted). Two graph types occur:

- **TYPE A, 15 labeled graphs**, degree multiset (4,3,3,3,3). The degree-4 seat sends two copies of each original rank; every degree-3 seat sends two copies of one rank and one of its other rank.
- **TYPE B, 30 labeled graphs**, degree multiset (4,4,3,3,2). Degree-4 seats send two copies of each rank; degree-3 seats send two plus one; the degree-2 seat sends one of each original rank.

Each edge exchanges ONE physical card from each endpoint; the eight exchanges use physically distinct outgoing cards. All swaps occur before the game, creating a normal legal FIVE initial deal.

**THEOREM:** Every resulting deal admits a complete six-round winning schedule, with exactly one card per seat per round, NO rank collisions in any round, and the consecutive counter advancing from 1 through 10. This holds for **every** original pairing of ranks, every one of the 45 graphs, and every permitted outgoing-rank orientation. Seven swaps were H576's limit; eight swaps here require a different mathematical mechanism.

### Proof, part 1: universal chronological appointments

H569 and H575 proved for every pairing of 10 ranks into five exclusive monopoly-owner pairs that there exist five cuts partitioning the consecutive ranks into six nonempty chronological blocks, **separating each player's two original ranks**. Call the designated row for rank r by t(r), in {0,1,2,3,4,5}. Then t(1) <= ... <= t(10), and t(a) != t(b) for the two original ranks of any seat.

For an exchange edge e=(u,v), sending original rank x from u and y from v, forbid exactly the designated counting time of **u's other original rank** and **v's other original rank**. It therefore has a set L(e) of **at least four permissible rows among six**. The two forbidden rows may coincide.

We must choose one row from each edge's list such that edges sharing a seat get different rows. This is an **edge-list-coloring** problem. H576's elementary 3-degeneracy greedy proof breaks here: eight-edge exchange graphs can have line-graph cores of minimum degree four.

### Proof, part 2: two explicit nonzero coefficients settle ALL possible lists

For the eight exchange edges e_0,...,e_7 of a graph G, define the eight-variable **line-graph polynomial**

    P_G(x_0,...,x_7) =
      product_{0 <= i < j <= 7, e_i intersects e_j} (x_i - x_j).

P_G evaluates nonzero precisely when the rows assigned to incident exchange edges differ. By Noga Alon's **Combinatorial Nullstellensatz** (1999), if a monomial with exponents d_i has nonzero coefficient and total degree sum d_i = deg P_G, then P_G is nonzero somewhere on ANY product of sets with at least d_i+1 permitted values for each variable. In particular, if all exponents are at most 3, ANY arbitrary four-element lists suffice.

We computed the following **exact integer coefficients** in the two representative line-graph polynomials, without approximation or randomness:

| Type | Eight exchange edges in variable order | Exponent vector (d_0,...,d_7) | Total degree | Exact monomial coefficient |
|---|---|---|---:|---:|
| A (4,3,3,3,3) | 01,02,03,04,12,13,24,34 | (1,1,3,3,2,3,3,2) | 18 | **-2** |
| B (4,4,3,3,2) | 01,02,03,04,12,13,14,23 | (2,2,3,2,3,2,3,2) | 19 | **-3** |

Every exponent is <=3; both coefficients are nonzero. Every eight-edge simple graph on five vertices is isomorphic to one of these types, so relabeling vertices and variables transfers the certificate. Hence **every eight-edge graph is 4-edge-choosable**, and the required exchanges can always be assigned to six permissible game rows. In fact the graph result is stronger: ANY arbitrary color lists of four or more colors work, even if they are unrelated to the game.

This is a compact **computer-assisted exact algebraic certificate**, not merely an observed absence of coloring failures. Both coefficients are verified in TWO mathematically independent ways:
1. Exact integer symbolic expansion with degree-capped monomial dynamic programming, accumulating the factor (x_i-x_j) for every intersecting edge pair.
2. Independently implemented **multivariate finite-difference/Lagrange interpolation** over a large prime, recovering the exact signed coefficient. The number of polynomial factors is at most 19, bounding each coefficient by 2^19; the chosen prime exceeds twice that bound, making the signed lift exact.

References: [Noga Alon, *Combinatorial Nullstellensatz*, Combinatorics, Probability and Computing 8 (1999), 7–29](https://doi.org/10.1017/S0963548398003411); [Dvořák, *A Strengthening and an Efficient Implementation of Alon–Tarsi List Coloring Method*, Electronic Journal of Combinatorics 31 (2024)](https://doi.org/10.37236/12058).

### Proof, part 3: build and play the six rows

Start from the unchanged monopoly deal. At each seat reserve one original card of rank r in its designated counting row t(r), for BOTH original ranks. Also reserve one physical source card for each outgoing exchange in the row just assigned by the edge-coloring. The forbidden-row construction prevents any outgoing card from conflicting with the reserved count of its owner's OTHER rank. Proper edge coloring prevents two outgoing exchanges from requesting the same seat's one-card slot in a row. At most two copies of each original rank go to exchanges, leaving a third copy for its counting singleton. Fill the remaining seat/row cells with the unused original cards.

Because the original deal gives each rank exactly ONE seat owner, every full row has five **distinct** ranks. The reserved chronological ranks therefore count in correct 1..10 order.

Now perform in the assigned row the actual reciprocal swap of the two exchanged cards for each edge. Disjoint exchange edges may share a row, but no seat exchanges twice in one row. Therefore the **multiset of ranks within every row is invariant**. The final six-row table uses precisely the redistributed initial hands, still has one card per player per row and five distinct numerical ranks per row, and still counts 1 through 10. QED.

## Exact quantitative certification, without double-counting parents

Each resulting rank-by-seat matrix has **six ranks split (1,1,1) across three seats** and four ranks split (2,1) across two seats. The numbers of distinguishable physical-card deals per end matrix is consequently

    (3!)^6 * 3^4 = 3,779,136.

The two degree profiles produce DISJOINT seat-multiplicity classes:

- Type A: one seat holds six numerically distinct ranks; four seats hold one double and four singleton ranks.
- Type B: two seats have six distinct ranks; two seats hold one double; the last holds two doubles.

They are also disjoint from **all H570–H576 previously certified classes** by the final seat profiles.

To count UNIQUE end matrices, not parent/graph/swap descriptions, exhaustively reverse every candidate end matrix:

1. Each rank split (2,1) reveals its monopoly-origin seat: the owner of its surviving double.
2. Each of six (1,1,1) split ranks can have any of its THREE current one-copy holders as original owner.
3. Enumerate all assignments that give precisely TWO original monopoly ranks per seat. For each, reconstruct all directed rank transfers and retain it only if every transfer is reciprocal with multiplicity one per unordered pair, and the resulting graph has exactly eight edges of the stipulated type.
4. If the resulting matrix has m admissible monopoly origins, its contribution to the 113,400-original-parent description census is **1/m**, not 1.

There are 945 x 5! = **113,400** labeled monopoly parent matrices, and each is isomorphic under numerical rank relabeling. The complete **194,400-canonical-description inverse census** yields:

| | Type A | Type B |
|---|---:|---:|
| Labeled exchange graphs | 15 | 30 |
| Valid outgoing-rank selections per graph | 7,776 | 2,592 |
| Canonical-parent descriptions | 116,640 | 77,760 |
| Weighted unique results per canonical parent | 177,920/3 | 34,640 |
| Distinct numerical rank-hand matrices over all parents | **6,725,376,000** | **3,928,176,000** |
| Additional distinguishable original physical deals | **25,416,110,555,136,000** | **14,845,111,335,936,000** |

Exact inverse-origin histograms:

- Type A: m=1:27,840; m=2:46,080; m=3:1,440; m=4:23,040; m=6:7,680; m=8:1,920; m=12:7,680; m=36:960.
- Type B: m=1:7,680; m=2:43,200; m=4:13,440; m=6:9,600; m=8:1,920; m=12:1,920.

**These are counted physical deals, not a success rate measured in actual legal games.**

| Proven FIVE open-hands class | Distinct physical initial deals |
|---|---:|
| All earlier H570–H576 classes | 6,586,222,589,465,400 |
| **New H577 eight-exchange classes** | **40,261,221,891,072,000** |
| **NEW total certified** | **46,847,444,480,537,400** |

Total possible original FIVE deals, treating physical copies as distinguishable, is **30!/(6!)^5 = 1,370,874,167,589,326,400**. Thus the exact guaranteed **lower bound** on the fraction of winnable original FIVE deals becomes

    46,847,444,480,537,400 / 1,370,874,167,589,326,400
      = 413116794361 / 12088837456696
      = 0.03417340963023494...

That is **3.41734%**, approximately **one in 29.26 original FIVE deals**, or **7.11-fold** the previous rigorously certified coverage (0.48044%). It does **not** mean that only 3.417% of games are winnable; unrestricted five-player winnability could still be 100%.

## Reproducible verification and honest status

- [Exact proof source, construction and inverse census](h577_eight_swap_choosability.py): stand-alone Python standard library + previously audited H575 pair/cut lemma; verifies both graph coefficients exactly, constructs legal win schedules, and enumerates all 194,400 canonical origin descriptions.
- [Independent skeptical checks](test_h577_eight_swap_choosability.py): independently interpolate BOTH coefficients; validate original 4/5/6 STANDARD hand sizes, one-card rules and round limits; replay new FIVE certificates through the canonical physical-deck [game engine](game.py); independently invert random end matrices by brute-force rank-source assignments; re-run the entire census.
- Local checks completed: both original exact-polynomial coefficients and independent finite-difference counterparts agree; complete 194,400-description corrected count succeeds; 600 new sampled original-parent winning schedules in source, 800 additional source/independent numerical game checks, and 1,000 independently brute-inverted new ending hands all pass. Do not double-count these as disjoint physical deals.
- [Four-job remote independent verification workflow](https://github.com/udeudeude/solving-count-to-10/actions/workflows/h577-eight-swap-five.yml): tests, separate complete census, and two disjoint 1,200-certificate original-parent shards. Check completed job status before calling them independently verified; a queued workflow is not a pass.

## Research judgment / negative control

This is a substantive change of technique from H576: greedy 3-degeneracy DOES NOT settle eight-edge graphs. The small exact nonzero algebraic certificates settle arbitrary four-element lists in both graph isomorphism classes. This is much stronger than testing 8-card exchange feasibility on many samples.

However, merely generating increasingly broad subclasses is not yet equivalent to solving a random private-hand STANDARD game. Future work should attempt **NINE exchanges** (the five-vertex graph missing one edge), where the class-II nature of K5 introduces five or more unavoidable exchange time colors, and attempt a transformation from **arbitrary** FIVE hands to a certified parent-row-permutation scheme. Parallel priorities: unrestricted full-information universal proof or genuine impossible-deal witness for FOUR/FIVE, and superior LEGAL private-hand 4/5/6 policies with properly conditioned posterior and untouched championship holdout discipline. Existing champions FOUR H384 / FIVE H398 / SIX H196 are unchanged, and no new championship holdouts were consumed. THREE remains secondary. Do not retroactively count these December 12 advances as December 2–8 pilot successes.


### H577 remote independent audit closure

**FINAL independent GitHub verification: ALL FOUR H577 jobs SUCCESS** ([run 48963366106](https://github.com/udeudeude/solving-count-to-10/actions/runs/48963366106), December 12): all **8 skeptical tests PASS** (including separate algebraic interpolation, complete inverse census, canonical 4/5/6 game rules, **1,100 full original-engine FIVE replays**, 160 independent brute-force origin inversions), standalone **194,400-case exact census PASS**, and **2 x 1,200 separate original-parent constructive shards PASS**. These are deterministic proof/certificate audits, NOT legal hidden-hand wins. 
