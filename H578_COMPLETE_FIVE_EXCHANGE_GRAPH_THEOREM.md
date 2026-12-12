# H578: Any simple graph of reciprocal exchanges preserves a FIVE-player open-hand victory

**December 12, 2026. Computer-assisted finite theorem and exact physical-deal enumeration.** Applies to original FIVE-player STANDARD: exactly three copies of each rank 1–10, six cards per player, six simultaneous rounds, one played card per seat per round, and a singleton counting rule. **This is an offline, full-information existence result, not a legally playable hidden-hand policy.** No discussion or hand disclosure after dealing is assumed in actual play.

## Theorem: not merely nine exchanges, but all ten

Begin with **any** pure numerical-monopoly FIVE deal: each of the five players holds all three copies of two distinct ranks, so all ten ranks are partitioned into five exclusive pairs.

Choose **any simple undirected graph** on the five players. For each edge, exchange **one original card in each direction**; all exchanged cards at a player are distinct. Require only that a player sends **at most two copies of each of their two original ranks**. No more than ten edges are possible. These exchanges take place conceptually *before* the game and define an ordinary dealt initial hand.

**Theorem:** Every such resulting initial hand has a complete six-round winning schedule with exactly one card per seat per round, **no rank appearing twice within any round**, and a consecutive public count reaching 10. The graph may have zero, one, or **all ten edges**. This strictly subsumes H570–H577's preceding reciprocal-exchange construction theorems, though it does not by itself cover arbitrary FIVE initial deals.

**Qualification:** The crucial ten-edge appointment statement below is a **computer-assisted proof** by exhaustive finite enumeration, not a closed-form graph-theory proof. The underlying mathematical reduction and enumeration exhaustiveness are explicit and independently testable.

## Proof, step 1: six strictly chronological rank-time groups

For every pairing of the ten ranks into five pairs, five of the nine possible boundaries between consecutive ranks separate the two ranks of every original player. This gives six nonempty chronological groups. The existence is an exact 945-matching finite lemma already proved in H569/H575, and is independently checked in [H578's exhaustive atlas](h578_ten_swap_atlas.cpp).

Fix the **smallest five-boundary bit mask** that separates every parent pair; for each rank r write `t(r)` for its group, numbered 0 through 5. In particular `t(a) != t(b)` for each original pair (a,b), and `t(1) <= t(2) <= ... <= t(10)`.

## Proof, step 2: complete ten-exchange scheduling lemma

Take the complete graph K5: every pair of players exchanges a card once. Every player then sends exactly **two of each of its original rank types**, one along each of four different edges, leaving their third copy of each rank available. For an edge e=(u,v) sending rank x from u and rank y from v, forbid only `t(x')` and `t(y')`, where x', y' are the *other* original ranks of u and v. At least four of the six time groups remain permitted.

We need to assign each of K5's **ten edges** a permitted group so that edges sharing a vertex get different groups. This is **not** a trivial application of arbitrary four-list edge colorability: K5 cannot even be edge-colored with four common colors (each color accommodates at most two disjoint edges, whereas ten edges need at least five colors). The particular chronological structure is essential.

**Exact finite certificate:** [h578_ten_swap_atlas.cpp](h578_ten_swap_atlas.cpp) checks the constrained scheduling problem for ALL

`945 unordered matchings of the ten ranks × 6^5 local outgoing-rank choices = 7,348,320 cases`.

At each vertex, the four incident edges choose a two-element subset that sends the lower original rank and its complementary two-element subset that sends the higher. There are exactly `C(4,2)=6` choices at each of five vertices. The complete graph's automorphism group is the entire permutation group of its five vertices, so seat-label permutations add no new case. Each matching uses the declared canonical five-boundary chronological cut. The verification builds all ten permitted-row bitmasks and searches all valid proper six-row edge colorings with integer bitmasks, deterministic branching and complete backtracking. It asserts no missing pairing, no source pattern, and no uncolored instance. **All 7,348,320 cases passed locally.** This is a finite exhaustive certificate, not Monte Carlo evidence.

## Proof, step 3: construct ordinary winning rows

Reserve, for each seat, one original card of each of its two exclusive ranks in their designated counting groups `t(r)`. In a row assigned to an outgoing exchange edge, put the corresponding original rank at each endpoint. That never conflicts with the **other** rank's reserved counting row by the permitted-list construction. Proper coloring prevents two outgoing edges occupying one seat's row. An outgoing card *may* coincide with its same-rank counting reservation; this consumes only one physical card. Fill all remaining empty seat-row cells using the surviving original cards. No source rank is oversubscribed because each has three copies, at most two outgoing edge requests, and one singleton reservation.

Every row has exactly five distinct numerical ranks: before exchanges each parent owns its two ranks exclusively. Chronological singleton reservations therefore count from rank 1 through rank 10 by the end of row 6. Exchange each requested edge's two cards **within its assigned row**; simultaneous edges in one row are vertex-disjoint, so every row's rank multiset stays unchanged. Every player still plays exactly one original card per row from their resulting exchanged initial hand. The count is unchanged, so the game wins.

## Proof, step 4: extend from complete K5 to ANY simple exchange graph

Suppose only a subset of edges is really exchanged, with each player sending `c_a <= 2` cards of their original rank a and `c_b <= 2` of b. Player degree is `d = c_a + c_b <= 4`. Exactly `4-d = (2-c_a)+(2-c_b)` graph edges are absent at that vertex. Assign to those absent edges the remaining original ranks needed to bring the hypothetical outgoing source counts to exactly 2+2. Choices at the two ends of each absent edge can be made independently.

This **completes the hypothetical exchanges to K5**, so the verified ten-edge scheduling lemma applies. Construct its original *preexchange* six-row schedule; now execute **only the original real exchanges**, omitting the fictitious ones. Every executed exchange still changes ownership of two cells within the same row and preserves that row's multiset. The result is precisely the actually exchanged initial hands and still wins. **QED.**

A separate [constructive Python solver](h578_complete_exchange_constructor.py) builds the full graph completion, finds the appointment coloring, produces actual original-deck hands and six winning rows, and checks the whole-game singleton count. [Skeptical tests](test_h578_complete_exchange_constructor.py) independently solve row appointments using subset-state **row-matching dynamic programming** and replay through the canonical unmodified game engine.

## Exact NEW numerical and physical deal census

The source [h578_nine_ten_census.cpp](h578_nine_ten_census.cpp) independently enumerates every nine-edge and ten-edge source-rank assignment for a canonical parent. It then **inverts every final matrix** to count all compatible monopoly parents, solving an exact cover on the 20 directed seat-to-seat transfer arcs. A nine-edge parent has exactly one missing undirected edge; a ten-edge parent has none. Rank-majority patterns anchor the sources of all (2,1)-split ranks; sources of (1,1,1)-split ranks are explicitly enumerated, with no hidden-hand inference in game policies.

| Exactly reciprocal swaps | Canonical descriptions | Weighted descriptions per parent after inverse-origin correction | Distinct numerical rank-hand matrices, all parents | Physical deal multiplier per matrix | **Additional distinct winnable physical deals** |
|---|---:|---:|---:|---:|---:|
| 9 (K5 minus an edge) | 77,760 | 62,920/3 | 2,378,376,000 | `6^8 × 3^2` | **35,952,825,452,544,000** |
| 10 (complete K5) | 7,776 | 1,492/3 | 56,397,600 | `6^10` | **3,410,147,207,577,600** |

Why the weighting matters: the same final deal can have **multiple** compatible initial pure-monopoly parents. For each canonical parent description with `m` possible parents, add `1/m`, then multiply by `10! / (2!)^5 = 113,400` labeled parent matrices. Each rank split across three different seats has six distinguishable physical-copy allocations; each rank with a two-copy/one-copy split has three.

**Exact inverse-origin histograms**, source-verified over every canonical description:

- Nine exchanges: `m=1:1920; 2:19200; 4:24960; 6:4800; 8:11520; 12:7680; 16:1920; 24:3840; 36:1920`.
- Ten exchanges: `m=6:192; 12:2880; 16:1920; 24:1920; 32:384; 36:480`.

These two new classes are **mutually disjoint** and disjoint from prior H570–H577 counts: the nine-exchange class has exactly **eight** (1,1,1)-split ranks; the ten-exchange class has exactly **ten**; previous classes have fewer. Consequently:

| Quantity | Distinguishable original FIVE deals |
|---|---:|
| Previous certified FIVE lower-bound class, through H577 | 46,847,444,480,537,400 |
| New nine-exchange class | 35,952,825,452,544,000 |
| New ten-exchange class | 3,410,147,207,577,600 |
| **Cumulative proved-winnable subclass lower bound** | **86,210,417,140,659,000** |
| All possible original FIVE physical deals | 1,370,874,167,589,326,400 |

The guaranteed-winnable lower bound is now **6.28871848189%**, approximately **one in 15.902** original FIVE deals. It is NOT an estimate of the true open-hands success rate, which might be 100%, and emphatically NOT a legal private-policy win rate.

## Verification, limitations and next priorities

**Local evidence completed:** Full C++ appointment atlas **7,348,320/7,348,320**; independently enumerated nine-edge atlas **73,483,200/73,483,200** (a redundant crosscheck, because completion already proves it); exhaustive nine/ten exact inverse census **77,760 + 7,776 source descriptions**, independently implemented from the coloring search; separate Python constructor **2,000 arbitrary graph schedules** and skeptical real-engine/independent row-DP tests **400 fresh cases** passed. The full numbers are mathematically exact conditional on code correctness, not merely sample estimates. **Independent GitHub workflow completion must be checked before labeling the new remote jobs successful.**

The narrow proven universal statement is **for all arrangements obtainable via simple reciprocal exchanges from a pure-monopoly parent**. Universal original-deal solvability for FIVE remains unproved. FOUR's seven-round 8/8/7/7 variant also remains unresolved; SIX's full-information winnability was previously proved universally (H560). Established **legal** private-information champions FOUR H384, FIVE H398, SIX H196 are unchanged, no untouched championship holdouts consumed, and three-player work remains secondary.

**Next conceptual targets:** Can an arbitrary five-player hand be *reversed* to a pure-monopoly parent by a sequence of more general transfers, swaps with repeated seat pairs, or multiway cycles while preserving chronological counting rows? That could prove a genuinely universal FIVE theorem. In parallel investigate analogous FOUR transformations with two unplayed cards and conduct prospective, properly policy-conditioned complete-game comparisons for real private-hand protocols. This H578 result does not retroactively change the December 2–8 pilot outcome.
