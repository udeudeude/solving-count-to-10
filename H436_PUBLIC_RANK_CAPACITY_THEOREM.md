# H436: Public multiplicities can never expose a non-extinction two-round rank-capacity failure

**December 10, 2026. Exact mathematical theorem for FIVE and SIX standard; not a playable policy or victory result.** [Executable theorem](h436_public_rank_capacity.py), [independent finite enumeration](test_h436_public_rank_capacity.py). H433 supplies genuine 30-card reachable examples of the hidden-hand obstruction that remains after this negative public-information theorem.

## Claim and proof

At the start of the last TWO rounds of FIVE or SIX, each seat holds two cards. Public attributable history reveals the exact remaining counts M_r in {0,1,2,3}, with sum 2n, as well as current needed target t. If every required rank t..10 survives (M_r>=1), then **some integer cut c between t-1 and 10 has a rank-wise feasible first/last row assignment of n cards to each row**. In this relaxed assignment, every rank t..c occurs once in the first row, every rank c+1..10 once in the second, and all remaining rank copies and obsolete cards are assigned somewhere. The qualifier is crucial: we *ignore which private player owns each copy*. The theorem does **not** imply an actual winning schedule for the real game.

Let R=11-t required distinct ranks; N=sum of surviving copies at required ranks; O=2n-N obsolete cards. For a proposed cut c, all required ranks <=c must appear exactly once in row one, and all needed ranks >c must have all copies *except one* in row one. The number of mandatory first-row cards is

A(c) = (c-t+1) + sum_{r=c+1}^{10}(M_r-1).

We can fill its remaining n-A(c) slots from the O obsolete cards exactly when n-O <= A(c) <= n. If this holds, the complementary second row is filled automatically and the indicated rank partition is constructed explicitly. If a needed M_r=0, no winning schedule is possible.

**Why a valid c always exists when all needed M_r>=1:** A(t-1)=N-R and A(10)=R, so the endpoint values sum N=2n-O and hence straddle the midpoint N/2. Moving the cut across one needed rank changes A by 2-M_r, one of -1, 0, +1. Such an integer walk between opposite sides of N/2 cannot skip the entire integer interval [n-O,n], which contains N/2. Therefore some cut satisfies the rank-capacity constraint, QED. No random or asymptotic assumptions.

All 599 possible nonextinct required-rank multiplicity vectors for FIVE and 2,006 for SIX that are compatible with 2n total cards and 0..3 copies per rank were independently finite-enumerated; each yielded an explicit conserved-rank two-row assignment. The second test directly enumerates unconstrained rank-copy partitions and checks the formulas on independent synthetic examples. These are count-vector enumerations, not 599/2006 actual game win experiments.

## Consequence and sharp limitation

If no needed rank is publicly extinct, **public per-rank counts and aggregate row capacity alone are fundamentally incapable of certifying an unwinnable last-two-round position**. This says something much more precise than merely "public information is incomplete." H433's two original reachable secret-hand assignments both preserve the same public counts and legal observed rows but differ in feasibility: residual (7,8),(9,10) gives disjoint private time-cut intervals and no winner, while swapping to (7,9),(8,10) admits winning cut c=8. The missing ingredient is rank co-location by *seat*, not aggregate counting.

The impossibility of rank-only detection does NOT forbid more powerful publicly attributable **action history** inference or each player's private certificates. H436 treats counts only, not the likelihood of the observed earlier choices under the team's prearranged codebook. This is an information-theoretic obstacle and a next-generation protocol constraint, **not** a claim that no legal cooperative strategy can improve.

FOUR has a different final hand geometry (3/3/2/2 after five rows; 2/2/1/1 after six) and is explicitly NOT covered by this theorem. No THREE variant experiments, no holdout consumption, no champion change. Qualified champions H384 FOUR / H398 FIVE / H196 SIX.


## Sharpness: triple copies are essential

The step bound of at most one is not incidental. In a **counterfactual** five-player, two-round rank-only puzzle permitting *four* remaining copies of a rank (not the original Hunter deck), let current target be 7 and remaining counts of 7,8,9,10 equal **4,4,1,1**, with no obsolete cards. All four needed ranks survive and there are exactly ten cards. Yet the required first-row card counts over cuts c=6,7,8,9,10 are **6,4,2,3,4**, never the required five. No rank-only two-round victory is possible; the first transition skips five because rank7 has four copies. This counterexample proves why the special original-deck maximum multiplicity three matters mathematically, rather than being a convenient enumeration limit. The H436 independent skeptical test includes this exact sharpness witness. It makes no claim about legal original thirty-card games, where four copies of a rank are impossible.
