# A fourth public Bayesian responder after a selected six-player team

## Claim: lawful conditional-expected noninferiority

Fix the deterministic predeal BookSix convention, and let H be the three
publicly attributable opening rounds. The previously published
BestPublicNominationSix procedure deterministically selects a three-seat
team T(H), plus a complete public table giving every designated seat's
action for each *hypothetical* private two-card hand. The three selected
players look up only their own privately held hand, never their teammates'
real hands. This plan is common knowledge before fourth-round play.

Choose a fourth player p(H) from outside T(H): the first nonmember in the
cyclic seat order beginning at (target-1) mod 6. This choice is PUBLIC and
independent of any remaining real hand. All other players retain exactly
their prior fourth-round instructions, and fifth-round play is forced.

Condition on a particular reachable H and private hand h of p(H). For each
of p's two possible fourth-round cards a, define

  V(H,h,a) = sum_z w(z | H,h) * 1[the resulting fourth + fifth rounds win].

The sum is over every complete hypothetical allocation z of all other
players' cards, consistent with the observed BookSix opening and h. The
weight is the number of physical-copy assignments supporting z. The other
three specialists' plays are read from their PUBLIC contingency tables,
not from anyone's actual hidden hand. Every non-specialist plays BookSix.
The exact final-two-round evaluator respects simultaneous collisions and
compulsory one-card play, including the final forced reveal.

FourthMetaSix keeps the original fourth-seat BookSix action a0 except
when V(H,h,a1) > V(H,h,a0) for its other held card a1, in which case it
plays a1. Thus for every H,h with positive probability,

  V(H,h,FourthMetaSix) >= V(H,h,BestPublicNominationSix).

Integrating over h and H proves unconditional conditional-model
noninferiority. This is not pointwise superiority: changing an action can
rescue one actual deal and lose another. Nor is it global four-seat
optimality: the three existing contingent plans are kept fixed, not
reoptimized after the fourth responder changes.

## Independent checks and interpretation

- The implementation independently enumerates the fourth player's
  physically possible opponent pairs, not actual opponent cards. Its
  posterior mass must reproduce the existing ExactPublicPosterior count.
- The same exact evaluator with the team disabled reproduces the
  independently implemented single-seat exact_action_scores function.
- Tests also check no decrease in own conditional win score, deterministic
  public fourth-seat nomination, frozen opening, one attributed card per
  active seat and independent full-game replay.
- All five new skeptical tests passed in
  [the development workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/47194835699).
  Two seeded development cohorts are part of the same workflow and must
  be interpreted separately from its mathematical checks.
- The new strategy uses far more computational work than any human-playable
  table convention, and remains conditioned on a correct BookSix likelihood.

## Scientific status (2026-12-03)

A *weak* expected-value theorem is established under the exact model, and
the implementation's focused checks passed. **Strict improvement and actual
win-rate benefit are NOT established** until the independent development
results are inspected and subsequently frozen holdouts are completed.
Development seeds 97200000 and 97300000 were predeclared in the workflow,
180 paired games each; both compare ThirdSix, BestPublicNominationSix,
FourthMetaSix on the same hands. A fresh holdout must use entirely different
seeds and be frozen before examining its outcomes.

Unorthodox hypothesis H31: the productive use of a fourth specialist
should be formulated as a *publicly nominated marginal best response*, not
another uncoordinated independent optimizer. The existing six-player
all-specialists experiment warned against independent optimization. Here
the fourth player **models the selected trio's actual contingent plans**.

No conclusions about five- or four-player empirical improvement follow
from this six-player proof. Five-player FourthFive already has a different
fourth-seat exact best response; four-player discretionary seats are
structurally limited by unequal hand sizes.

## Development update (2026-12-03)

Two disjoint paired *development*, not confirmation, cohorts completed under
[workflow 47194835699](https://github.com/udeudeude/solving-count-to-10/actions/runs/47194835699).
Cohort A, seed 97200000: meta team 36/180 and fourth responder 39/180,
4 rescues and 1 regression. Cohort B, seed 97300000: meta 40/180 and
fourth responder 43/180, again 4 rescues and 1 regression. Pooled
**82 versus 76 wins / 360**, paired gain **+1.6667 +/- 1.7154**
percentage points (approximate 95% half-width). The interval includes zero.
The five skeptical checks and all three focused development jobs passed.

This changes neither the theorem nor the claim of pending empirical promotion.
True independent confirmation was predeclared in
[the frozen 12,000-deal workflow](.github/workflows/fourth-meta-confirm.yml),
seeds 97400000 and 97500000 (6,000 per cohort). These must not be
retrofitted or retuned to improve the observed holdout result.

## Frozen independent actual-game confirmation (2026-12-03)

All jobs succeeded in [run 47195170913](https://github.com/udeudeude/solving-count-to-10/actions/runs/47195170913). Two previously untouched 6,000-deal same-hands cohorts:

| Cohort | Previous public meta | Fourth responder | Rescues | Regressions |
|---|---:|---:|---:|---:|
| 97400000 | 1169 | 1192 | 51 | 28 |
| 97500000 | 1223 | 1249 | 55 | 29 |
| **Total** | **2392/12000** | **2441/12000** | **106** | **57** |

This confirms **+0.40833 percentage points**, approximate paired 95% confidence interval **+0.19992 to +0.61674** points. Each cohort independently favors the challenger. This is evidence for a *legal computational* six-player champion, not an omniscient policy or a human-friendly protocol. Previous 20.250% and current 20.3417% were obtained on different cohorts and must not be directly subtracted. The 57 regressions are consistent with the conditional expectation theorem; they disprove any mistaken claim of dealwise dominance.
