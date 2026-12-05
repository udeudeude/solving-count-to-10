# A tiny exact posterior hiding inside FOUR STANDARD

Status: exact combinatorial theorem; experimental team challenger.

FOUR STANDARD deals 30 cards to four seats as 8,8,7,7.
The first six simultaneous rounds consume four cards each. The two long
seats retain two cards apiece, and the other two seats hold one each.
There are just six physical cards left. After conditioning on one
long-seat player's own private pair, the other hands contain only four
physical copies, allocated as (2,1,1).

Therefore the complete unseen labeled-card posterior has at most
4! / 2! = **12 assignments**. Public attributed moves made in the
preceding six rounds exclude those hypothetical allocations whose
reconstructed original hands could not have produced their moves under
the exact actual NeutralCutFour protocol. Every surviving allocation
has equal weight as a labeled-card assignment under the uniform
physical-card shuffle.

A designated long seat can exactly score either of its own two
seventh-round plays. All other seats retain their prearranged
NeutralCutFour actions: the opposite long seat chooses from its pair,
and both shorter-hand seats are compelled to play their remaining
card. In round eight only the two long seats have one forced card each.
The same complete-world posterior measures success in both rounds.

For any public six-round history H and own pair h, choosing the
candidate with the larger physical-count numerator gives weakly
greater conditional win probability than the old action. Averaging
over H,h proves **global expected noninferiority**, not pointwise
non-regression. It is possible to lose an individual deal that the
old reference would have won, as other players' unknown cards are
not made visible. The final 8th round respects unequal hand sizes.

Unlike FIVE/SIX posteriors of 2,520/113,400 maximum labeled worlds,
FOUR's seventh-round exact inference has at most twelve, an
unexpected *advantage* of its asymmetric 8/8/7/7 deal. This counts
only seventh-round worlds, not all earlier planning possibilities.

Freeze both long-seat alternatives; no joint optimization or
after-deal talk. Original engine and independently ordered enumeration
must agree. Development 448400000 x120; new holdouts
449400000 x10,000 and 450400000 x10,000. Do not promote merely
because a mathematical expected-value inequality holds.
