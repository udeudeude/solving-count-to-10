# Public posterior-optimal nomination: six-player STANDARD

**Claim (conditional on the BookSix opening and its exact physical-deal posterior).** From the same three publicly attributable opening rounds, a *publicly selected* specialist trio can achieve conditional expected team success at least as high as the fixed three-seat JointThreeSix plan, and hence at least as high as ThirdSix. This is a statement about a **legal decentralized policy family**, not an omniscient oracle and not a claim of pointwise victory or full-game optimality.

## Definition and proof

Let H denote the public transcript after three BookSix rounds. Let Z(H) contain every remaining complete allocation of the twelve cards consistent with H and with the precommitted BookSix action choices during the opening. Each compatible allocation z has its physical-card multiplicity w(z) > 0. Every candidate nomination mode m selects three seats from H alone. Each of those seats receives a public contingent plan mapping each *hypothetical* remaining private pair to the card it would play in round four. For a particular real deal, the player consults only its own pair. Other seats use BookSix and every card left is forced out in round five.

For each public mode m, the existing exact three-seat planner computes the integer expected-win numerator

    S_m(H) = sum_{z in Z(H)} w(z) 1[the complete plan for mode m wins on z].

The posterior normalization W(H) = sum_z w(z) does not depend on the nominee mode, a fact explicitly asserted in code. Define m*(H) as the mode with maximal S_m(H), resolving ties in the predeclared fixed, productive, reverse, collided order. Every player knows H, the mode list and the algorithm, so m*(H) is common knowledge without post-deal communication. The resulting expected win probability is max_m S_m(H)/W(H).

The fixed mode is among the candidates, so this cannot be smaller than fixed JointThreeSix's value. Its plan was independently proved conditionally no worse than ThirdSix on the same BookSix-conditioned posterior. Averaging over H preserves the inequality. **Strict** improvement follows as soon as a reachable H of positive probability has some candidate exceeding the fixed numerator.

There are no hidden-hand leaks: selecting the mode receives ONLY H, each seat's action receives ONLY H plus its own private pair, and no communication or revelation happens after dealing. This is an exact *common-information coordinator* (an informal “mixture of specialists”), not a centralized player who can inspect the deal. The final-round evaluation is the deterministic one-card game with simultaneous attributable plays and duplicates clashing.

## Reproducible exploratory evidence (2026-12-03)

Two distinct 1,200-deal development cohorts, 95000000 and 95100000, produced exact conditional expected gains over ThirdSix of **+1.619716 +/- 0.247488** and **+1.756032 +/- 0.251279 percentage points** (separate approximate 95% half-widths). Over fixed JointThreeSix, corresponding conditional expected gains are **+1.384282 +/- 0.240264** and **+1.560424 +/- 0.245036** points. Fixed mode remained available and won every tie.

On the same paired actual deals, ThirdSix won 211 and 215 games; the new public selector won 213 and 251. Thus pooled actual wins are **464 versus 426 / 2400**, or **+1.583 percentage points**, but one cohort has only a two-win margin. Do not promote a new empirical champion from development alone. Regression witnesses include 95000018 and 95100059; the public selection itself can sacrifice wins even while improving conditional expectation.

A strict reachable public witness is seed **95000018**: the productive nominated trio (3,0,2) has weighted score 18446 versus 13208 for fixed nomination, on equal posterior mass 90020. This is a **5.819-point conditional gain**, not a pointwise win guarantee.

The exact selector chooses nonfixed mode with strictly better expected value on 630/2400 sampled deals (all the nonfixed positive-support states). Actual-game error bars are much wider than exact model-expected error bars. The skeptical tests independently check identical posterior mass across modes, action-map legality, public-only selection, compulsory-one-card replay, and unchanged first three rounds. [Implementation](public_meta_team_six.py), [tests](test_public_meta_team_six.py), and [first verified development run](https://github.com/udeudeude/solving-count-to-10/actions/runs/47184936898).

## Holdouts, scope and next research

The **frozen untouched** paired confirmation cohorts are seeds 96000000-96005999 and 96100000-96105999, each 6,000 deals, run by [confirm_public_meta_six.py](confirm_public_meta_six.py) through [public-meta-confirm.yml](.github/workflows/public-meta-confirm.yml). The mode family and deterministic tie order are frozen before these runs. Do not edit them in response to holdout performance; do not promote until independent jobs complete and uncertainty/regressions are reported. The value theorem is conditional on the physical posterior implementation being correct; incorrect game rules or prior-action likelihoods would invalidate it.

This four-way computational choice is too complicated for unaided human play. A natural next experiment is to *distill* mode selection into a short public decision tree and measure the sacrificed conditional expected payoff, separately from the best computational policy. Generalize common-public nomination to FIVE only after rederiving its posterior; FOUR needs earlier opening redesign.
