# H505 exact original-deal self-monopoly frequency and throughput paradox

December 11, 2026. This is a combinatorial fact about the initial physical shuffled 30-card deal, NOT a game-winning estimate, private signaling capability, or an independent result from H503. All 4/5/6 deals have exactly three copies of every rank, and each of the 30 physical card positions is uniformly shuffled to a fixed player hand. FOUR has sizes 8/8/7/7, FIVE six each, SIX five each.

## Exact theorem for ONE fixed numerical rank

Let the actual hand capacities be `(s_1,...,s_n)`, summing to 30. The three physical cards bearing a single fixed rank occupy one of `C(30,3)=4060` equally likely unordered triples of positions.

- Probability all three copies reside in ONE seat: `[sum_i C(s_i,3)] / C(30,3)`.
- Probability at least TWO reside in one seat: `[sum_i (C(s_i,3)+C(s_i,2)*(30-s_i))] / C(30,3)`, since either all three share a seat, or exactly two share a seat and the third belongs elsewhere. Those alternatives are mutually exclusive.

| Standard variant | All three rank copies in one hand | At least two rank copies collocated | Expected number of fully monopolized ranks among 10 |
|---|---:|---:|---:|
| FOUR | 182/4060 = **4.483%** | 2380/4060 = **58.621%** | 0.4483 |
| FIVE | 100/4060 = **2.463%** | 1900/4060 = **46.798%** | 0.2463 |
| SIX | 60/4060 = **1.478%** | 1560/4060 = **38.424%** | 0.1478 |

The expected ranks are from linearity of expectation, NOT independence between ranks. The numerator counts have been independently validated by **all 4,060 physical position triples for EACH FOUR/FIVE/SIX deal geometry**, with a separate direct enumeration that does not use the closed-form expression. [Exact code](h505_private_monopoly_deal_theorem.py), [skeptical tests](test_h505_private_monopoly_deal_theorem.py).

## Counterintuitive strategy implication: knowledge creates serialization

Owning all remaining copies of a particular numerical rank `r` provides a perfect local **private monopoly certificate**: no teammate can play `r`. But the simultaneous one-card rule turns that privately certain possession into a **throughput bottleneck**. If the lone owner chooses any other rank, `r` cannot count in that round. Two copies held by that same seat do not allow that seat to put two of them into the same simultaneous row.

This is why H503 generalizes the H501 self-blockage proof from one privately held final copy (two public r copies) to **two own r copies plus one public** or **three own r copies plus no public**. H503 still requires a separately certified unique higher rank `v` that the champion would prematurely expend. The numerical frequencies above tell us private collocation itself is not rare, especially in FOUR. They do **not** measure the conjunction of all H503 action trigger requirements, which may remain exceedingly rare. A strong negative H503 result would identify timing and last-copy future-rank conditions as the major filters rather than absence of all self monopolies.

No after-deal team discussion, hand sharing, opponent-hand inspection, or implied eighth FOUR row. No promotion, no independent holdouts consumed.
