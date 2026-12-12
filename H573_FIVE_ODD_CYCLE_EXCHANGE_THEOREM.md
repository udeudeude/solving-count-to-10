# H573: all-seat FIVE exchange coverage, Hall iff theorem, and 3.107 trillion new certified deals

**December 12, 2026.** This is a new *full-information existence theorem* for FIVE-player STANDARD, not a legal hidden-hand strategy, not a measured live-strategy win percentage, and not a proof of universal FIVE solvability. Related earlier work: [H569](H569_FIVE_PURE_MONOPOLY_INTERVAL_TRANSVERSAL_THEOREM.md), [H570](H570_FIVE_ONE_ROW_PERMUTATION_CLOSURE_THEOREM.md), [H571](H571_FIVE_STAR_SWAP_CLOSURE_THEOREM.md), [H572](H572_FIVE_EXCHANGE_GRAPH_CLOSURE_THEOREM.md).

## New theorem: FIVE swaps covering both ranks at every seat always preserve a win

Begin with ANY physical five-player pure rank-monopoly parent: player i holds three copies of each of two distinct ranks a_i,b_i, and the five pairs partition ranks 1..10. Propose **five physical pairwise card exchanges** between distinct players. Every player participates in exactly **two** exchanges, sending **one original card of rank a_i and one of rank b_i**. Different players never select the same physical card. Repeated edges between two players are permitted.

**Theorem:** Every such exchanged original physical deal is winnable in SIX simultaneous standard one-card-per-player rounds, with no rank repeated within any round.

The complete exchange multigraph has five vertices, each degree two, no loops. Its **only** two possible component structures are (a) a simple five-cycle, or (b) a triangle on three seats plus a double edge joining the other two. There are no other 2-regular loopless multigraphs on five vertices.

### The proof, including the exact five-edge Hall criterion

By H569, assign to each rank r a prescribed counting time t(r) among six rounds, such that t(r) never decreases as r increases and every original monopoly seat's two ranks have distinct times. To ensure six distinct counting times occur across 1..10, choose FIVE distinct numerical boundaries separating each seat's rank pair. H571's explicit greedy cut procedure always supplies such boundaries. Therefore the map r -> t(r) attains each of the six values 0,1,2,3,4,5.

For an exchange edge e between seats u and v, suppose u sends rank x and v sends rank y, with other original ranks x' and y'. To reserve x and y in a single common row of the pre-exchange winning schedule, **only** counting times t(x') and t(y') must be avoided, since those are the times the endpoints are obliged to play their *other* rank. The list A_e of permissible rows therefore has at least FOUR members of the six-row set.

Here is an exact strengthening of H572's matching argument:

**Five-request lemma.** For five sets A_1,...,A_5, each of size at least four in a six-element universe, a system of five distinct representatives exists **if and only if** the union of all five sets has size at least five. Proof: any subfamily of k<=4 sets automatically has a union of at least four, hence at least k. The only nontrivial Hall inequality is k=5. Equivalently, failure is possible **only** if all five allowed sets equal the SAME four-element set; then each edge forbids the SAME two rounds.

Assume that failure occurs. Then all five edge-forbidden-time sets are the same pair {p,q}. But player i sends one a_i along one edge and one b_i along its other edge. Thus the first exchange forbids t(b_i) and the second forbids t(a_i). It follows that **all ten** original rank counting times t(1),...,t(10) belong to {p,q}. This contradicts their previously established coverage of **all six distinct rounds**.

Consequently Hall always provides five distinct exchange rows. Reserve the original designated counting copy of each rank at its prescribed time and both exchanged endpoint cards in each edge's allocated row. Each original rank is reserved once for counting and once for its exchange, within its three original copies. Fill every other original hand/row location with the remaining cards of that seat. Since ranks were initially monopolized, there are no collisions. This original six-row schedule counts 1 through 10, and exchanging the two designated played cards in each exchange row changes the *owners* of the planned cards while leaving the **numerical multiset of every row unchanged**. It is therefore an exact six-row winner with the exchanged initial hands. QED.

**Important correction from skeptical reasoning:** An initial intuition attributed the extra five-edge guarantee to the *oddness* of the five-cycle. That is **not** the valid proof: local forbidden labels at opposite ends of an edge need not agree. Indeed the original H572 five-edge forbidden-time counterexample **already contains a three-cycle whose three participants each send both original rank types**: its edge indices (0,3,4) form such a triangle, yet no distinct five-row matching exists under the specified cuts. Thus "some odd cycle" is specifically **DISPROVED** as a sufficient hypothesis. The obstruction-killer is **coverage of all ten rank counting times across all five seats**, which forces at least six distinct forbidden times globally. This also proves the triangle-plus-double case where the last two seats supply the otherwise missing rank-time coverage. The committed implementation explicitly asserts one outgoing card of EACH original rank at EACH of all five seats; an arbitrary three-cycle alone cannot pass the certificate.

### Why this does not contradict the five-edge counterexample in H572

H572's exact fixed-cut failure uses all FIVE exchanges among only THREE players. There the two unaffected players' original ranks provide no forbidden-time coverage. All five edges can indeed have the same four permissible rows, violating Hall.

H573 covers all FIVE players, with each sending one of each of its own two ranks. Both conditions are crucial. We have proved a **larger sufficient theorem**, not that every five-exchange collection or any original FIVE deal is winnable.

## Exact count of new FIVE physical initial deals

Every resulting hand in either H573 family has numerical multiplicity profile **(2,2,1,1)**: two copies of each of the original two ranks, plus one imported rank from each exchanged card. Therefore the two rank types retained twice identify the UNIQUE pure-monopoly parent, and each imported rank identifies its original majority seat. These singleton-to-majority edges reconstruct the UNIQUE exchange graph. The two graph types are disjoint because one reconstructs a five-cycle and the other a triangle plus double edge. Earlier H570/H571/H572 subclasses had fewer than five seats of profile (2,2,1,1), so there are **no duplicates across the cumulative count**.

There are 945 x 5! = 113,400 labeled pure-monopoly parent rank configurations. A labeled five-cycle has (5-1)!/2 = 12 undirected shapes, with 2^5 rank-to-incident-edge orientations. A triangle-plus-double has C(5,3) = 10 triangle vertex sets and 2^3 orientations of the triangle vertices; the two parallel edges exchange the two rank types and do not contribute another distinct final hand choice. Every one of ten numerical ranks loses exactly one of its three physical copies, giving **3^10** distinct original physical ownership assignments per final rank-hand matrix, with no extra (3!)^10 multiplier.

| Disjoint class | Numerical rank-hand matrices | New distinct physical deals |
|---|---:|---:|
| Five-cycle swaps | **43,545,600** | **2,571,324,134,400** |
| Triangle plus parallel double swap | **9,072,000** | **535,692,528,000** |
| **New H573 total** | **52,617,600** | **3,107,016,662,400** |
| Prior H570+H571+H572 | | 525,788,739,000 |
| **Cumulative certified FIVE deals** | | **3,632,805,401,400** |

The exact physical sample-space denominator remains 30!/(6!)^5 = 1,370,874,167,589,326,400. Hence the new lower bound on FIVE perfect-information solvability probability under uniformly shuffled physical original deals is

    3,632,805,401,400 / (30!/(6!)^5)
      = 32,035,321 / 12,088,837,456,696
      = 0.0000026499918718202018...

This is about **one original deal in 377,360**, compared with the previous certified **one in 2,607,272**. The new rigorous class is **6.91 times** as large as the previous combined certified family, but still comprises only approximately 0.000265% of all deals. Do not invert this statement into a claim that the remaining deals are impossible: their status is unknown.

## Reproducible exhaustive and skeptical validation

* [H573 constructive source](h573_odd_cycle_five_exchange.py) constructs legal real six-round winners, verifies all physical card stock, compares unchanged row multisets before/after ownership swaps, and computes the exact disjoint physical counts.
* [Independent canonical-game skeptics](test_h573_odd_cycle_five_exchange.py) replay H573 schedules with the **unmodified** original `game.play` engine, verify the exact 4/5/6 standard hand lengths and seven/six/five legal round horizons, reject illegal five-swap witness assertions, verify physical-copy arithmetic and check uniqueness of the 464 motif final hands for the worst-case adjacent rank-pair parent.
* The source's finite Hall audit covers **all 945 rank pairings x 12 five-cycles x 32 rank assignments = 362,880** allowed-row configurations. The independent skeptic also covers **all 945 x 10 triangle choices x 8 orientations = 75,600** triangle-plus-double Hall configurations, hence **438,480** structurally distinct checked allowance patterns.
* Independent stand-alone local implementation on the physical combinatorics: **362,880** five-cycle Hall checks, **75,600** triangle-plus-double Hall checks, **4,065** fresh full six-round five-cycle certificates, further triangle-plus-double certificates, and **464/464** distinct final hands from one canonical parent. These checks validate the construction; the theorem rests on the Hall proof.
* [H573 independently triggered two-job GitHub workflow](https://github.com/udeudeude/solving-count-to-10/actions/workflows/h573-five-odd-cycle.yml) runs the complete source audit and the original-game skeptical tests separately. **Do not claim remote PASS until actual jobs complete.**

### Interpretation and next steps

This is a genuine **mathematical breakthrough in breadth, not a solution to hidden-hand play**. Five independent exchange appointments cannot be scheduled solely from a "four legal times each" inequality, but **global rank-time coverage across all participants** repairs the exact Hall obstruction. This is a stronger cross-disciplinary timetabling insight than graph parity.

Next: (1) generalize the exact Hall coverage certificate to cases in which only four players exchange but their forbidden-time union nevertheless covers at least three rows; (2) search exact six-exchange schedule assignments that allow disjoint endpoint exchanges in the same row and can reach ordinary original deals; (3) pursue FOUR unequal-seat analogues and legal FOUR/FIVE/SIX full-game policies with correct hidden information. The full-information SIX theorem (H560) and legal qualified champions FOUR H384, FIVE H398, SIX H196 remain unchanged. No untouched championship holdouts, live-policy changes, or THREE-variant optimization.
