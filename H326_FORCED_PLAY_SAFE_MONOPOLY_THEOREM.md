# H326: When the H325 two-copy certificate becomes collision-proof despite compulsory play

**Exact theorem for STANDARD FOUR/FIVE/SIX, verified by independent slot enumeration.** [Reproducible exhaustive enumerator](h326_guard_geometry.py).

Suppose a needed target rank has **exactly one** publicly played copy, leaving two. All active players are obliged to play one private card. The public rule nominates one ordinary target claimant (owner). A nonowner may instead play the target **only when personally holding both remaining copies**. All other nonowners abstain from the target and play an available different card.

**Stronger than H325:** When every active player's remaining hand has *at least two cards*, this rule guarantees **zero target-rank collisions in the entire simultaneous round, including compulsory plays**, for *every* physical hidden-card allocation. Proof: (i) if owner has target, no other player can hold both copies; (ii) if a nonowner has both, owner has zero and no other nonowner has both; (iii) a nonowner with just one target must have a nontarget alternative because its remaining hand has size >=2. Thus exactly zero or one target is played. The caveat about *forced target-only hands* in H325 becomes irrelevant for stages with >=2-card active hands; it matters when one-card hands occur. Nothing in this theorem guarantees successful complete counting, survival of OTHER ranks, or access to a target in every allocation.

Uniform two-target-slot null after one round, for sole-owner seat 0, exact nominal unique target plays:
- FOUR [7,7,6,6]: **154/325 -> 205/325**, improvement 51/325, zero collisions.
- FIVE [5,5,5,5,5]: **110/300 -> 150/300**, improvement 40/300, zero collisions.
- SIX [4,4,4,4,4,4]: **86/276 -> 116/276**, improvement 30/276, zero collisions.
After two rounds SIX [3]*6: **48/153 -> 63/153**. All 58 (player count, legal stage, nominated owner) cases are cross-checked by direct slot pair enumeration and an independent binomial coefficient formula in source, pointwise for every target placement. The uniform two-slot null does NOT describe the policy-conditioned original 30-card posterior.

**Sharp boundary:** With only one card in an active hand, two different singleton target holders may both be forced to play. The pointwise guarantee ends, even though its voluntary-claimant part remains true. No communication, partner-hand access, or hidden-deal selection is required to implement the rule.

**New falsifiable trial:** H326 applies this fully collision-proof certificate only in SIX's second/third rounds after H317's fixed initial charter, builds the altered-original-deal Bayesian fourth/fifth-round optimizer, and compares actual game wins against H196/H323/H317 on two independent paired 300-deal blocks per predeclared mode. This prevents a known failure mechanism *locally*, without assuming the complete-game objective improves. Original engine invariant tests cover all three counts. Championships and untouched confirmation holdouts remain unchanged until evidence meets the existing strict gate.
