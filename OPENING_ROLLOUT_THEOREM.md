# Private opening rollout: conditional best response versus finite-sample experiment

## Predeal agreement and legitimate information

Select seat 0 as a one-round specialist. Everyone follows the unchanged
FOUR `PluralityRescue`, FIVE `five_champion`, or SIX `BookSix`
convention, except that seat 0 can replace their **first** card. All subsequent
choices, including their own, follow that original convention as a function
only of private hand and public attributable history.

Seat 0 knows only its initial hand `h`. The untouched physical deck contains
three copies of values 1..10. Conditional on `h`, every allocation of the
remaining *physical* copies to opponent seats of their specified sizes has
equal probability. Randomly shuffling a list of the remaining card copies
therefore samples the exact conditional law. Initial sizes are 8,8,7,7 for
FOUR; 6 each for FIVE; 5 each for SIX. The experimental program seeds its
simulated worlds **only from the sorted own hand, seat, and player count**.
It never accesses any actual unplayed opposing cards or the real deal seed.

## Exact (idealized) conditional theorem

Let `B` be the fixed baseline strategy, `W(a,H)` be the binary full-game
victory when the chosen seat opens with held value `a` in hypothetical
complete deal `H`, all other and later actions following `B`.
Conditioning only on own hand `h`, define

`Q(a | h) = E[W(a,H) | h]`.

The ordinary baseline action `b(h)` is a legal candidate. Thus the *exact*
optimizer `argmax_{a in h} Q(a|h)` has a conditional win probability at
least `Q(b(h)|h)`. Averaging over private hands preserves that inequality.
No assumption about coordinated actual hidden hands is needed because the
other player policies are fixed for this thought experiment.

**Important limitations:** the implemented policy uses a finite Monte Carlo
estimate, not exact `Q`. It chooses an alternative only when the sampled
paired improvement exceeds `penalty * sqrt(number of discordant simulated
worlds)`; that is a regularizing heuristic, **not** a formal lower confidence
bound or a noninferiority proof for the implemented policy. The policy can
lose games the baseline wins. Moreover, the theorem says nothing about
combining this changed opening with previously optimized Bayesian endgames,
whose posteriors would have to be reconditioned on the new opening.

## Unorthodox hypothesis H46

A fixed prearranged seat could approximately repair the **decentralized
assignment problem** through hypothetical-model rollouts, even though it
has no access to another player's actual cards. This is a
partially-observed-control best response, not an illegal omniscient plan.
Crucially, the objective is final victory, not first-round count progress.

Frozen family: one designated opening specialist, all held first-round
actions eligible, 96 hypothetical physical deals per *private hand*,
one-standard-deviation discordance penalty, no postdeal communication,
no downstream modifications. No search over actual held-out outcomes.
Independently reserved cohorts: FOUR 147400000 and 148400000 (300 each),
FIVE 147500000 and 148500000 (2,000 each), SIX 147600000 and 148600000
(3,000 each). The run uses exactly the repository engine and
independent public-trace replay on its opening audited deals.

The preceding self-contained pilot (NOT confirmation) used 100 samples and
the same decision rule. SIX seed range 143600000..143601199 yielded
142 wins versus 134 for unchanged BookSix on 1,200 paired deals: 33
rescues/25 regressions, +0.667 percentage points with approximately
+/-1.24 points paired 95% half-width. This is *inconclusive*. Its
local simulator was independently checked against the published
FOUR plurality 64/100 smoke benchmark at 53000000; the new GitHub
experiment will use the actual engine and additional skeptical checks.

Interpretation is predeclared: do not promote a computational champion
unless untouched paired cohorts show a clear advantage over the existing
FULL computational champion with an appropriately conditioned posterior.
The current experiment compares only against the **unchanged simple
opening** within each count, not against FifthFive/BestValueFourthSix.
