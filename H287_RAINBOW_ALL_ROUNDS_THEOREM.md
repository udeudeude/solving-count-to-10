# H287: all-round rainbow extension of first-round 1+2 progress

**December 8, 2026. Exact theorem for original FOUR/FIVE/SIX one-card STANDARD.**
[Executable offline constructor](h287_rainbow_calendar.py) ·
[Independent skeptics](test_h287_rainbow_calendar.py) ·
[Source-frozen matched physical ablation](h287_ablation.py).

## Exact theorem

For **every** original dealt FOUR/FIVE/SIX game, a full all-30-card
calendar with (i) exactly one **1** and one **2** in simultaneous round
one and (ii) **no in-round duplicate rank in any remaining round**
exists **if and only if** the six copies of ranks 1 and 2 are not all
concentrated in one player's hand. In particular, **every SIX deal**
has such a calendar, whereas FOUR and FIVE have extremely rare but
real concentrated obstruction deals. This strengthens H282 and H283:
not merely counting 1+2 on the first round, nor merely avoiding
collisions throughout, but doing *both at once* for an entire all-card
physical schedule.

### Proof (constructive)

Necessity follows from the one-card-per-player rule: a seat holding
all six 1s/2s cannot play both in the first round.

For sufficiency fix *any* distinct seats A holding 1 and B holding 2.
Have these seats play 1 and 2 in round one. For the other n-2 seats,
connect each seat to the ranks 3..10 it holds. Any k of those seats
collectively possess at least 5k-4 cards of ranks 3..10, because each
has at least five cards and at most four of the six low cards remain
outside A/B. Each rank occurs at most three times, so these k seats
collectively have at least ceil((5k-4)/3) different ranks 3..10.
Since 5k-4 > 3(k-1) for every k>=1, this is at least k different
ranks. **Hall's marriage theorem** gives distinct choices for all
remaining seats. Round one therefore has no duplicate rank and
counts both 1 and 2.

Remove round one. The remaining hands have d=4 cards apiece for SIX,
d=5 for FIVE. Every rank occurs at most three times, hence the
player/rank bipartite multigraph has maximum degree d. By **König's
line-coloring theorem** it admits a d-color proper edge-coloring.
Every player therefore spends one card of a unique rank each round
for d additional rounds.

For FOUR, after round one the original two long seats have 7 cards
each and the two short seats have 6 each. Reserve different-rank
cards from the two long seats for the final eighth round, possible
because each seven-card long seat contains at least three different
ranks (only three copies of any one rank exist). The four residual
hands now have d=6; the identical edge-coloring argument applies
for rounds two through seven. Append the different-rank reserved
two-seat final round.

The program constructs these matchings explicitly by adding
fictitious rank-balancing seats, repeatedly finding perfect matchings,
and deleting their edges. Fictitious seats never play.

**Critical legal limitation:** This proof chooses actions with access
to **all hidden hands after dealing**. This is an *illegal omniscient
physical scheduler*, NOT a decentralized no-discussion strategy and
NOT a winning timetable guarantee. The first-round obstruction rates
FOUR 70/593775, FIVE 5/593775, SIX 0 were already proved in H282;
they are not new H287 probabilities.

## Frozen empirical falsification of an appealing optimization intuition

Six independent original-deck blocks (2x1000 each count) compare two
different *omniscient* deterministic edge-coloring heuristics:
a first-round single-rank-1 anchor versus first-round paired 1+2
anchors. Both factor the remaining cards by identical deterministic
matching. This is an **offline all-hands ablation**, never champion
comparison. Forcing paired anchors can *lower* the chance of actual
whole-game success even while weakly increasing first-round progress,
because it changes the future color decomposition. These observations
are about two particular factorization rules, not a causal theorem
that counting 2 early is bad. The single-anchor rule already counts
2 in the first round on most sampled deals.

All exact physical results, matched rescues/regressions, source seeds,
and independent original game replay are preserved in
[H287 ablation source](h287_ablation.py). GitHub Actions must finish
before independent verification of these numbers is asserted.

H286's worst-deal no-talk first-round upper bounds remain FOUR 50%,
FIVE 40%, SIX 40% for counting both ranks. The gap between physical
existence (H287) and private feasibility (H286) is the central
unresolved design problem. A live protocol needs own-hand and public
attributable plays only, a correctly recomputed posterior if its
opening changes, and untouched paired original-game holdouts.

No THREE computation; existing champions FOUR H262, FIVE H216, SIX
H196 are unchanged. **Proof / verification / empirical offline
observation / playable conjecture are distinct.**
