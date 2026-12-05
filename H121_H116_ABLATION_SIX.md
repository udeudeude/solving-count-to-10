# H121: Does public signaling help SIX after controlling for the exact planner?

## What is being tested

H120's signal-only protocol won 114/600 development games versus H116's
129/600, but its combination with a 2,000-world exact team won 130/600.
That superficially positive single-game difference does not establish
any benefit from the signal: the competing exact plan was initialized
from H116 while H118's no-signal plan was initialized from the older
shield. H121 is a preregistered **matched-baseline ablation** of the two
components on NEW, previously unused original-engine physical deals.

The two direct comparisons are:

* H116 **without a signal**, with an exact public team planner initialized
  from H116 (cap 2,000 or 10,000).
* H120's **signal**, followed by the exact public team planner initialized
  from the same H116 (matching cap and optimization passes).

Both are compared separately against H116 and against each other on the
identical physical six-player deals; signal-only is also retained to
measure card-resource costs without a planner. The published H118
old-shield-started planner is NOT used as the no-signal causal control.

## Legal, common-information prescriptions

SIX has 30 physical cards, exactly three of each number 1..10, and six
five-card hands. In each round every nonempty hand contributes exactly
one card simultaneously; public history then reveals the attributable
rank from each seat. After three rounds each seat has a private pair.
There is no exchange of cards, postdeal discussion or hand reveal.

H116 changes the old shield **only** when the fourth-round decision
is being made: \`len(history)==3\`. Therefore the first three public
actions under H116 and old shield coincide, but their fourth-round
pair-to-card prescriptions can differ. H117's posterior construction
may share physical support with the old opening, but the H121 team
optimizer must **initialize every hypothetical fourth-round pair
prescription from H116**, not from the old shield. The code adds
\`reference_id="h116"\` explicitly to the existing exact planner,
separately caching it from \`"old"\` and \`"signal"\`.

**Theorem (public conditional monotonicity):** On any reachable
third-round prefix with at most the predeclared rank-world cap,
enumerate all H116-compatible physical residual allocations and
weight them by labeled-card combinatorial multiplicity. Initialize
every seat's private-pair action from H116. A coordinate update
changes one pair prescription only for strictly positive change in
exact joint team winning mass; pairs from a given seat are mutually
exclusive in a physical world. Every completed pass therefore
weakly improves H116 conditional winning mass on *that same*
unmodified public prefix. Without signaling, the prefix distribution
is the reference H116 distribution, but **pointwise** improvement
over H116 is not proved. With signaling, the public-prefix
distribution changes, so no population improvement follows from
the conditional theorem. The H120 posteriority explicitly uses
the signaling policy, never the H116 old-history likelihood.

## Frozen DEVELOPMENT design and falsification

* Cohort A: SIX seeds 981600000 through 981600299, n=300.
* Cohort B: SIX seeds 982600000 through 982600299, n=300.
* Precommitted arms: H116, unsignaled exact H116 cap2k and cap10k,
  signal-only, signaled exact H116 cap2k and cap10k. Two passes, fixed
  forward seat ordering. No parameter selection inside these cohorts.
* Verify original physical-source replay for all divergent traces,
  actual private pair membership in posterior support on audited
  games, exact conditional mass nondecrease, public attribution,
  identical opening cuts within paired arms, and unchanged immediate
  progress from any changed obsolete signal.
* Report rescue/regression pairs, confidence intervals, unrounded
  cohort wins, exact-plan coverage and number of altered signal games.
  No candidate is to be promoted from these development data.
  A credible positive result requires a separately frozen, untouched
  confirmation against the current SIX champion.

## Unorthodox hypotheses ledger

* **H121A (signal as a costly sensor):** The communication value of an
  obsolete card may be outweighed by the physical card consumed,
  independently of the benefit of a stronger downstream planner.
  Prediction: signaled exact loses to unsignaled exact at equal cap.
* **H121B (the weaker computational budget wins):** A smaller publicly
  precommitted exact-world cap can outperform a larger one because
  exact conditional planning is not pointwise safe against the
  incumbent, and more public states permit additional regressions.
  This does NOT contradict conditional-expectation monotonicity.
* **H121C (posterior switch without progress):** The third-round
  signal may change compatible world counts enough to move the game
  across a computation cap even when the count itself is unchanged.
  This is testable through separately reported coverage, not just
  victories.

A result of zero or negative matched-ablation gains would be evidence
against spending further trials on this signaling alphabet; pursue
different earlier-round prescriptions or rigorous capacity bounds.

Only FOUR/FIVE/SIX one-card source/champion tests are prerequisites.
All new optimization and simulation is on SIX STANDARD. THREE
two-card is intentionally outside the optimization objective.

## Methodological correction before promotion

The H121 development policies retained H117/H120's historically frozen
**residual-deck** weighting, which an independent triple-copy rank
enumeration has now shown is NOT exact physical posterior weighting
following policy-dependent public actions. H121 remains a valid pairwise
physical *strategy comparison* and preserves frozen reproducibility, but
its earlier physical-exact conditional-expectation theorem and any
population nonregression inference must be withdrawn. H122 separately
corrects the original-deal weighting using NEW development seeds.
