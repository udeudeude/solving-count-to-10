# H575: six-exchange timetable theorem and a 10.34-fold expansion of certified FIVE deals

**December 12, 2026.** Original FIVE-player STANDARD, one card per player per simultaneous round, six full rounds, three distinguishable physical copies of each rank 1..10. This is a **constructive perfect-information / offline mathematical theorem**. It is NOT a legal strategy without postdeal information sharing, and it does NOT prove universal FIVE winnability. FOUR and SIX qualified playable strategies remain untouched.

## Main result

Take **any** initial FIVE pure numerical-monopoly structure: each of five seats owns three copies each of two distinct ranks, with the ten ranks partitioned into five pairs. Select a **simple undirected graph of six exchanges** on the five seats, with degree sequence **(3,3,2,2,2)**. For every graph edge, exchange one card from each endpoint; at degree-three seats, require two outgoing copies of one original rank and one of the other; at each degree-two seat, require one of each original rank. The six exchanges thus send exactly twelve physical cards, never more than two copies of a rank from its original owner.

**Theorem:** Every resulting initial deal is winnable by a collision-free, six-row open-hands schedule. This holds for **every one of the 945 possible rank-pair matchings, every one of the 120 seat-label assignments, every one of the 70 labeled six-edge graph shapes, and all 288 legal outgoing-rank assignments per graph**.

No after-deal discussion is allowed in actual play. The witness scheduler has full information and is strictly a retrospective existence proof, never a live playable protocol.

## Lemma 1: every pair ownership admits a nearly balanced six-way chronological division

For every perfect matching of the ten numerical ranks into five pairs, there exist **five cut positions among the nine gaps** between consecutive ranks. These divide ranks 1..10 into six **nonempty consecutive blocks**, with no original owner's two ranks in the same block, and block-size multiset either:

* **(1,1,2,2,2,2)**, for 936 of the 945 rank matchings, or
* **(1,1,1,2,2,3)**, for the remaining 9.

This is an **exact finite combinatorial lemma**, proved by exhaustive complete enumeration, not sampling: enumerate all 945 unordered perfect matchings by taking the least unpaired rank and pairing it with every possible partner recursively; for each, enumerate all C(9,5)=126 different five-cut subsets; reject cuts containing any original owner-pair within a block; inspect sizes. The deterministic 50-line verifier in [the source](h575_six_exchange_pair_flow.py) independently agrees with the differently implemented enumeration in [the skeptical tests](test_h575_six_exchange_pair_flow.py). Every possible pairing has a certificate. A sharp example requiring a three-rank block is (1,2),(3,4),(5,8),(6,7),(9,10).

Call the six chronological blocks *counting rows*, indexed 0..5, and let `t(r)` denote the block containing rank `r`. The map is nondecreasing as ranks increase, hits all six values, and puts the two ranks owned by any one seat in different rows. Its largest block contains three ranks and **at most one block has size three**. Consequently **any six distinct ranks occupy at least three different counting rows**: two blocks together contain at most 3+2=5 ranks.

## Lemma 2: six pairwise card swaps can always be scheduled at six distinct times

For each exchange edge `e=(u,v)`, write `x` for its outgoing rank at seat `u`, `y` for the outgoing rank at seat `v`. Write `x'` and `y'` for the other original rank at each endpoint. Assigning this exchange to row `q` is safe whenever

    q != t(x')  AND  q != t(y').

There are six rows and at most two forbidden row indices, hence every exchange has **at least four allowed rows**. A distinct allowed row for every one of the six edges is guaranteed by Hall's marriage theorem:

**Subsets of at most four edges.** Each allowed-row set already contains at least four rows, so every subset of size 1..4 satisfies Hall.

**Every subset of five edges.** Remove the sixth edge. At most two participants have lost one of their two outgoing rank types, so **at least three original seats still send both types** among those five edges. The counting times of their six distinct original ranks all appear as forbidden times among the five edges. Lemma 1 says these six ranks occupy **at least three different rows**. If five allowed sets had a union of at most four rows, all five would have to be identical four-element sets, and **all their forbidden times would lie in the same two-row complement**. Contradiction. Every five-edge subset has at least five allowed rows.

**The complete six-edge set.** For any counting row `q`, at most three original ranks are scheduled to count there, one per original seat. At a degree-three seat, the outgoing *other* rank occurs on at most two edges, so that seat can make row `q` forbidden on at most two edges. At a degree-two seat, each rank is sent exactly once, so it can forbid `q` on at most one edge. Since only two seats have degree three, even a three-rank counting row can be forbidden by at most **2+2+1=5 of the six edges**; smaller blocks by at most four. Therefore **every one of the six row indices is allowed by at least one edge**. The union of all six allowed-row sets contains all six rows.

Hall holds for every subset, so all six exchanges receive distinct permissible chronological rows.

## Constructing the actual victory

Start from the pure-monopoly deal. Reserve one original rank-`r` card in its designated chronological counting row `t(r)`. Each of the five seats has its two reserved singleton ranks in distinct rows. Reserve every exchange edge's two outgoing physical cards at its newly assigned safe row.

These reservations do not conflict: exchanges have distinct rows; an edge explicitly avoids the other original counting rank at either endpoint; and if an exchange happens on the counting time of the rank it sends, the same card occurrence can fulfill both reservations. Each original rank is sent along at most two edges, leaving sufficient stock among its three copies. Complete the remaining empty seats/rows using their unreserved original cards. Each row contains five different ranks, because each original rank belongs to one original seat. The counting sequence advances from 1 to 10.

Finally execute all six prescribed pairwise ownership exchanges **within their assigned rows**. Every row's rank multiset is preserved exactly, while each seat's total six-card multiset becomes its exchanged initial hand. The six rows remain collision-free and count 1..10 chronologically. **QED.**

## Exact counting: a necessary duplicate correction

There are **945 x 5! = 113,400** labeled original pure-monopoly rank-hand matrices. There are **70** labeled simple six-edge graphs of degree sequence (3,3,2,2,2), comprising **60** with the two degree-three seats connected and **10** without that edge. Each graph has **6 x 6 x 2^3 = 288** possible original-rank source assignments: six choices at each degree-three seat, two at each degree-two seat.

This gives 113,400 x 70 x 288 = **2,286,144,000 descriptions**. But counting descriptions as distinct resulting deals would be wrong.

The resulting numerical hands have two seats with multiplicities **(2,1,1,1,1)** and three with **(2,2,1,1)**. Eight ranks have unique majority owners (2+1 distribution), reconstructing their original owners. Two ranks are split 1+1+1, and their original owners must be the two degree-three seats. Only **two original ownership possibilities** remain.

Both are valid precisely when the two centers are adjacent, form a triangle with a common third seat, and both centers sent their doubled source rank along the center-to-center edge and along their edge to that common third seat. Switching the two split-rank original owners then reverses these two exchange routes while preserving all final cards and all other rank movement. With different third destinations the reciprocal exchange conditions break, so there is no second representation. There are **60** eligible labeled graphs, **2 x 2** duplicated-rank choices at the two centers, and **2^3** orientations at the remaining degree-two seats: **1,920 ambiguous descriptions for each pure-monopoly parent**. Each such numerical hand has exactly two descriptions, so half of these are duplicates.

The exact corrected number of distinct resulting rank-hand matrices is:

    113400 x (20160 - 1920/2) = 2,177,280,000.

Each has two ranks split (1,1,1), with 3!=6 physical-copy assignments each, and eight ranks split (2,1), with three physical-copy assignments each. Thus there are **(3!)² x 3⁸ = 236,196 distinct physical five-seat card deals per numerical matrix**.

| Certified FIVE category | Exact distinguishable-card original deals |
|---|---:|
| H570–H574 previously certified | 55,059,288,089,400 |
| **H575 newly certified, disjoint** | **514,264,826,880,000** |
| **New cumulative guaranteed FIVE class** | **569,324,114,969,400** |

H575's two (2,1,1,1,1) seats and three (2,2,1,1) seats distinguish its entire class from the previously counted H570–H574 final-seat profile classes, so the totals are disjoint. The total original physical sample space is **30!/(6!)⁵ = 1,370,874,167,589,326,400**. The new exact **lower bound**, not an estimate of the actual winnability probability, is

    569324114969400 / (30!/(6!)^5)
      = 5020494841 / 12088837456696
      = 0.000415300053374...,

or **0.0415300% of all original FIVE deals**, approximately **1 in 2,408**. This is **10.34 times the previous cumulative mathematically certified class**. The remainder is not proven impossible.

## Reproducibility, skepticism and limits

[H575 constructive source](h575_six_exchange_pair_flow.py) supplies the exhaustive balanced-cut enumeration, exact exchange-graph and source selection, six-row Hall matching, actual winning schedule, physical deal census and independent reconstruction of possible parents.

[H575 independent skeptical tests](test_h575_six_exchange_pair_flow.py) check the unchanged 4/5/6 one-card deal sizes and horizons; enumerate all 945 ownership pairings and 126 cut patterns independently; replay **all 20,160** six-exchange variants of one deliberately adversarial pure-monopoly parent through the repository's actual `game.play`; verify **18,240** one-parent and **1,920** two-parent inversions; brute-force six-edge time matchings for **2,500** fresh random original-parent examples, replaying every physical game; and reject illegal card sources and repeated graph edges. Local six skeptical tests passed; local construction also passed 3,000 additional fresh parent/graph certificates. **Independent GitHub verification now completed ALL 3/3 jobs SUCCESS** ([verified run 48952370444](https://github.com/udeudeude/solving-count-to-10/actions/runs/48952370444)): one canonical original-game skeptical job ran all six tests, and two separate source jobs passed 3,000 and 7,000 fresh parent/graph checks. These independent confirmations do not replace the mathematical proof.

**Important scope:** This is an offline full-information sufficiency theorem and a certified class, not a communication-free private-hand playing policy. In the legal game, players observe their own hand and public attributable plays only; no postdeal strategy discussion or hand reveal is allowed. FOUR's 8/8/7/7 seven-round constraint, SIX's five-round constraint, existing legal champions FOUR H384/FIVE H398/SIX H196 and untouched championship holdouts are unchanged. Universal full-information winnability remains proven for SIX only; general FIVE and FOUR remain open.

**Next genuinely different research:** The six-exchange timetable is not enough to reach a typical random FIVE deal. Study a cycle of **seven or more ownership exchanges** using disjoint simultaneous edges in the same counting row or reassignable public counting reservations; pursue exact adversarial four-player chronology and policy-conditioned legal decentralized strategies. Avoid treating continued subclass counting as equivalent to solving the real cooperative-information problem.
