# H286: a sharp 4/5/6 first-round *rainbow-hyperedge* information obstruction

**2026-12-08. Exact theorem for original STANDARD one-card games.**
[Reproducible exhaustive code](h286_rainbow_no_talk.py) ·
[independent original-engine skeptics](test_h286_rainbow_no_talk.py).
This is NOT a complete-game win-rate bound, a legal winning strategy, or
a claim that an omniscient physical schedule is impossible.

## Theorem

For any preagreed one-card-per-active-seat policy, including policies that
may use arbitrary predeal shared and private randomness, there exists an
original 30-card legal deal on which the probability of counting BOTH
rank 1 AND rank 2 in the **first simultaneous round** is at most:

| STANDARD player count | Worst-deal first-round 1+2 upper bound |
|---|---:|
| FOUR, unequal 8/8/7/7 hands | **2/4 = 50%** |
| FIVE, equal six-card hands | **4/10 = 40%** |
| SIX, equal five-card hands | **8/20 = 40%** |

This improves on H282's bound for counting rank 1 alone (75%, 60%, 60%)
by measuring meaningful two-rank first-round progress. These are *adversarial
single-deal* bounds, not the uniformly shuffled average, and do not
limit counting ranks later.

Strikingly, **every one of the constructed worlds permits counting 1
and 2 simultaneously with full knowledge of the deal**: there are three
different seats each holding one 1 and one 2. The failure is entirely a
distributed information-coordination obstruction, not physical scarcity.

## Constructive proof

Take n=4,5,6, and let S range over all three-seat subsets of n seats,
`choose(n,3)` equally weighted legal worlds. In world S, each seat in S
holds one rank-1 and one rank-2 card; all three copies of both ranks are
therefore fully allocated. Every seat outside S holds neither rank.

Distribute the remaining three copies of ranks 3 through 10 in a common
fixed way so that the *full own hand of a chosen holder seat* is identical
across every world in which that seat belongs to S. This is possible
even for FOUR's unequal hands: give seat s a fixed
`hand_size[s]-2` filler cards, then give each nonholder two of the
remaining `2(n-3)` filler cards. The fixed total is
`30-2n` cards, leaving `2(n-3)` cards; every S is a full legal
original physical 30-card partition with the same fixed holder-private
hands. The exact constructed hands are executable in the accompanying code.

Fix the randomness of any no-talk policy. Since a chosen holder has the
same own hand in every world containing that seat, its first action is
one of three fixed categories: A (play 1), B (play 2), or O (play neither).
A nonholder cannot play either rank. If a,b,c seats respectively have
these categories (a+b+c=n), a three-holder set S permits the first
round to count both ranks **if and only if S contains one A, one B, one O**.
The number of successful sets is exactly `a*b*c`. This is the
number of *rainbow hyperedges* in the complete 3-uniform hypergraph
whose vertices have been colored in three types.

Its maximum over nonnegative integer a,b,c totaling n occurs at the
most nearly equal partition. For n=4,5,6, those are respectively
(2,1,1), (2,2,1), (2,2,2), giving 2,4,8 successful worlds.
Averaging equally over S proves that **some** original deal permits
at most the displayed bound. Averaging again over any random policy
preserves the bound. This accounts for predeal coordination and
private randomness, not merely independent deterministic seat behavior.

The bound is **sharp for this adversarial family** if shared predeal
randomness uniformly permutes an optimal public role-coloring of the seats:
then every S has the same success probability, the displayed value.
Sharpness *within the family* is not an optimality claim over all
original hands.

## Skeptical verification and implications

The independent checker enumerates all `3^n` fixed holder-action policies
and all `choose(n,3)` worlds, plus replays all **17,334**
holder-action/world combinations under the original `game.play`
one-card engine. It checks complete 30-card conservation, rank copies,
FOUR's unequal hand sizes and indistinguishable holder-private hands.
Any independent test failure invalidates the mathematical claim until fixed.

This theorem is a falsifier for seductive *universal first-round paired
tempo* protocols. Giving everyone the same public calendar or rotating
a single rank owner cannot overcome this opening information gap
in the worst case. Later publicly attributable plays may supply
information, so research must optimize **how the team learns without
destroying needed cards**, and must still test complete-game wins.

The H284 all-hand centralized five-round rank-pair calendar remains
an *omniscient* witness, never a lawful private policy. The H285
separately frozen more-exhaustive Bayesian SIX portfolio tests a lawful
candidate on actual paired original deals. FOUR H262, FIVE H216,
SIX H196 remain the verified champion registry. No THREE computation.
