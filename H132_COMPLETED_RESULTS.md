# H132: Completed 4/5/6 STANDARD planning-order experiment

All **seven** jobs in the [H132 reproducible workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/47582419740) PASSED: one independent 32-test skeptical job and six original-engine paired DEVELOPMENT cohorts. The outcome is **not a champion promotion**.

## Observed physical outcomes

| STANDARD player count | Cohort A: old → new | Cohort B: old → new | Total old → new | Rescues / regressions |
|---|---:|---:|---:|---:|
| FOUR (n450 each) | 329 → 329 | 320 → 320 | **649 → 649 / 900** | 0 / 0 |
| FIVE (n400 each) | 165 → 165 | 150 → 150 | **315 → 315 / 800** | 0 / 0 |
| SIX (n220 each) | 54 → 52 | 58 → 55 | **112 → 107 / 440** | 2 / 7 |

SIX's observed -1.136 percentage-point difference has approximate paired
95% interval **[-2.470,+0.197] percentage points**, with exact two-sided
paired discordant sign p=**0.1796875**. It is not a convincing negative
population result, but the challenger lost to the established champion
in *both* fresh physical cohorts, not merely on pooled data.

Actual independent source-engine physical rescue/regression witnesses:
SIX A first rescue 845600070, regression 845600026;
SIX B first rescue 846600169, regression 846600064. The SIX new
plan changed 7 and 11 complete game traces, respectively; in the 18
changed games, 9 changed outcome and 9 did not. All 18 changes were
source-replayed in the experiment, and early first-three-round traces
matched the frozen champion.

## Exact expected conditional changes

These numbers are **mathematical population predictions under the
fully enumerated original-physical-deal posterior**, estimated across
developmentally sampled public prefixes. They are not empirical wins.

| Players | Public cutoffs with eligible planning | Strictly improved contingent tables | Mean true expected improvement |
|---|---:|---:|---:|
| FOUR | 404 | 0 | **0.0000 percentage points** |
| FIVE | 332 | 15 | **+0.0234 percentage points** |
| SIX | 151 | 42 | **+0.1360 percentage points** |

The two independent SIX expected-gain means were +0.105214 and
+0.166756 percentage points; FIVE's +0.031231 and +0.015565.
FOUR's third pass was entirely inert in both cohorts. SIX's
nonconvex optimizer did respond to computational ordering, but
the improvement is too small and too variable to justify displacing
the confirmed strategy on empirical evidence or launching an enormous
holdout now. A positive theoretical expectation and a negative small
physical sample are *compatible*: the pointwise theorem never asserted
that individual games could not regress.

## Mechanistic conclusion and next testable wild idea

The seat order during *public hypothetical optimization*, despite
never creating actual sequential turns, really can change the SIX
contingent plan. It did so on 42 eligible public prefixes across
440 original physical games. That makes the unusual mechanism
**real**, rather than a mere code-path artifact. What failed is the
presumption that the resulting improvement is large in practical
physical victory rate.

**H133 prospective hypothesis (not yet tested):** The problem is not
that a third greedy sweep is insufficient. It is that every greedy
sweep begins in the *same* H116 basin of attraction. A better
comparator would initialize the common public Bayesian team plan
from several legitimate rank-dependent deterministic public
codebooks, optimize each to convergence, then publish the
highest original-physical-weight mass table. This is multi-start
discrete potential-game optimization, not a fourth sweep of
the same local optimum. Independent critic: optimizing harder
at an almost-completed endgame may still miss SIX's larger early
physical-exhaustion problem. Keep the early-stage option in
competition, not as an afterthought.

No decision of actual SIX agents can depend on another's true
unplayed cards or after-deal discussion. All numerical-mass
comparisons condition on public attributable play and the known
30-card deck.

## Preservation

Source: [H132 implementation](h132_planning_order_standard.py);
[theorem and preregistration](H132_PLANNING_ORDER_STANDARD_THEOREM.md);
[dedicated tests](test_h132_planning_order_standard.py);
[full workflow](.github/workflows/h132-planning-order-standard.yml).

Historical H129 FOUR, H127 FIVE, H126 SIX champions and all frozen
holdout controls remain untouched. The seven-day pilot still has
**eight** independently confirmed incremental improvements, not nine.
The complete large repository test suite on the new H132 commits
was still running at initial results publication; the dedicated
32 source tests and all six new development jobs passed.
