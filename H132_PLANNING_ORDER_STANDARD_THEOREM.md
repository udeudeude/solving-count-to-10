# H132: Imaginary planning order as a real strategic variable

## Question

All actual card selections are simultaneous. Nevertheless, the offline
public **coordinate-ascent order** used to construct a common contingent
strategy can matter because optimization is nonconvex. The player labels
do not denote chronological turns. They denote the order in which a
*publicly computed prescription table* is improved, before anyone acts.

Hypothesis H132A (counterintuitive): Reversing a purely computational
seat-update order, with **no change to the actual simultaneity of play**,
can locate better locally optimal decentralized plans for SIX.

Hypothesis H132B: One extra optimization sweep after the frozen champion's
two sweeps can improve original-deal conditional winning mass at FOUR,
FIVE and SIX, though its real-game incidence may be very small.

Hypothesis H132C: Selecting the better of forward- and reverse-ordered
SIX plans according to exact public conditional original-deal mass
can outperform either fixed ordering. A public deterministic selection
is a common-information coordination mechanism, not postdeal discussion.

## Implementation and mathematical guarantee

The three incumbent policies are frozen H129 FOUR
`CorrectedFourTeam(2,"initial")`, H127 FIVE
`CorrectedChampionFive(2)`, and H126 SIX
`CorrectedTeamSix(10000,False,2)`.

H132 preserves each incumbent's *entire opening* (6 rounds for FOUR,
4 for FIVE, 3 for SIX), including its rotating ownership, shields and
private numerical-monopoly rules. It changes only the terminal common
plan. For FOUR and FIVE the challenger uses three rather than two
coordinate-ascent passes. For SIX the challenger evaluates both
forward and reverse seat orders with three passes, then **publicly**
adopts the higher true original-deal weighted winning mass (forward
wins ties). All players independently compute the same seat tables
from public attributable actions, and each chooses using its own
two-card private type.

**Theorem (conditional noninferiority, subject to engine/posterior
correctness).** For every eligible public cutoff reached under the
unchanged incumbent opening, H132's expected number of wins under
the *physical initial-deal posterior* is at least the incumbent's.
Proof: Every coordinate update evaluates all exactly compatible
hypothetical physical worlds, weighs them using their original 30-card
deal multiplicity, and accepts a table flip only for positive
conditional weighted victory gain. A third pass from the two-pass
table therefore cannot reduce its objective. For SIX, forward
three-pass is an available candidate, and choosing the maximum of it
and reverse three-pass cannot be worse than forward two-pass.
Ineligible or over-cap public prefixes retain the *same* reference
plan. All earlier play is identical, hence averaging over public
prefixes preserves expected population noninferiority.

**Not established:** pointwise preservation of any individual prior
winning deal; strict gain; any guarantee a sample will exhibit
improvement; efficiency of computing both SIX plans. The numerical
posterior is an exact original-rank-deal weight under the deterministic
reference opening, not a magically observed opponent hand.

## Falsifiable original-game test

[Implementation](h132_planning_order_standard.py) |
[Independent original-engine tests](test_h132_planning_order_standard.py) |
[Reproducible paired development](.github/workflows/h132-planning-order-standard.yml).

Six precommitted disjoint developmental seed ranges:

| Players | Cohort A | Cohort B | Deals each |
|---|---|---|---:|
| FOUR | 845400000 | 846400000 | 450 |
| FIVE | 845500000 | 846500000 | 400 |
| SIX | 845600000 | 846600000 | 220 |

Paired actual physical games use the unmodified `game.play` with
`cards_per_turn=1`, independent source replay of changed games,
the original 30-card three-copies-per-value deck, and FOUR's 8/8/7/7
unequal hands. Independent checks confirm identical openings, public
attributable play, no actual opposing-hand access in policy, and exact
posterior monotonicity. Measure rescues, regressions, expected gains,
uncertainty, first witnesses and prevalence of strict table changes
**separately by player count**.

These are *development* samples, never a qualification for promotion.
If a candidate exhibits meaningful and independently replicated
physical improvement, prospectively freeze untouched confirmation
seeds. If it remains dormant, preserve the negative result and redirect
to early SIX coordination or a different terminal prescription family.

## Ledger and research priority

All tested variants here are FOUR/FIVE/SIX one-card STANDARD; zero
research budget to the secondary three-player two-card reference.
H132A/B/C are hypotheses until experiments complete, and the theorem
concerns conditional expectation rather than individual wins.

The earlier H131 full safe-subset synthesis is a distinct
worst-case-constrained FOUR experiment: it guarantees never losing an
H110 victory, at the cost of occasionally discarding H129's
expected-value gains. This H132 experiment instead changes the
unconstrained *search path* for H129/H127/H126's public plans.
