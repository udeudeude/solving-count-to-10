# H328 exact private-filler disagreement geometry across STANDARD 4/5/6

**Pointwise theorem.** With just three private cards in hand including exactly one current target card, H326's *obsolete-first* and *duplicate-first* singleton-nonowner fallback actions **must coincide**. After excluding the target, the two other cards are either the same rank (only one playable choice) or distinct ranks of multiplicity one (duplicate priority cannot break any tie). This is independent of public history and opponent holdings, assuming the eligible H326 pair-certificate branch is entered.

The two strategies can differ with four or more cards. Explicit legal own-hand counterexample: `target=2`, `hand=(2,1,3,3)`. H326 obsolete chooses **1**, H326 duplicate chooses **3**. Both are legal, non-target moves; they may lead to different future public inferences and resource availability.

Two independent exact enumeration algorithms in [h328_filler_action_geometry.py](h328_filler_action_geometry.py) agree on all constrained own-hand rank multisets with singleton target and other rank multiplicity at most three:

| Private hand size (including target) | Rank multisets | Different filler choices | Fraction of multisets |
|---:|---:|---:|---:|
| 3 | 450 | 0 | 0% |
| 4 | 1,650 | 120 | 7.27% |
| 5 | 4,860 | 750 | 15.43% |
| 6 | 12,060 | 2,472 | 20.50% |
| 7 | 25,980 | 5,880 | 22.63% |

SIX in its H326 second/third rounds has private-hand sizes 4/3, FIVE has sizes 5/4, and FOUR's originally unequal 8/8/7/7 cards shrink to 7/7/6/6 and then 6/6/5/5. The geometry therefore creates more *possible* filler-policy disagreements in larger FOUR/FIVE hands than in SIX late middlegame. It **does not** establish the probability of reaching the eligible branch under a real policy or frequency of encountering each hand, and does not establish any victory improvements. Rank-multiset counting assigns equal weight to distinct multisets, not original 30-card deals. In particular H326's observed identical SIX 600-game outcome aggregates are not a theorem about reachable transcript equivalence.

**Falsifiable cross-disciplinary hypothesis:** Some apparently distinct protocols become decision-theoretically identical under hand exhaustion, even though their declared priorities differ. An optimizer that ignores the shrinking action space wastes experiments; focus action-changing branches, conditional original-deck probability, and final-game gains. H328 instead explicitly tests whether minimal surgical intervention preserves existing safe play. Verify: `python h328_filler_action_geometry.py`.
