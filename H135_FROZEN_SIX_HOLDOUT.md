# H135: Frozen untouched independent SIX STANDARD H133 multistart holdout

**Prospective preregistration (2026-12-05 local / 2026-12-06 UTC).**
This document and seeds were committed **before** any outcomes from the
H135 cohorts could be accessed.

## Exact frozen contenders

- Control: independently confirmed H126 SIX corrected-posterior
  `champion_standard(6)`, frozen by the triggering commit.
- Challenger: `H133MultiStartSix(10000, 2)`, exactly five starting
  codebooks and two forward coordinate-ascent sweeps. No new seed
  search, tuning or alternative selected from holdout outcomes.
- Every game is one card per active player, 30 cards (ranks 1 to 10,
  three physical copies each), six five-card hands, simultaneous
  attributable public plays, no discussion or hand reveal after deal.
- Strictly paired ORIGINAL physical games, same shuffled hands and
  unchanged first three public rounds, independently source-replaying
  every changed trace.

## Frozen independent physical cohorts

- A: seeds **862600000..862604999**, 5,000 games.
- B: seeds **863600000..863604999**, 5,000 games.

These are disjoint from H133's development blocks 847600000..179 and
848600000..179 and from all earlier listed confirmations. Source
verification and skeptical tests must pass first. Full prospective
sample **10,000** deals. Do not inspect physical outcomes before the
code/workflow freeze; no sample-dependent modifications.

Report per cohort and pooled: champion and challenger win rates,
individual rescues and regressions, changed public tables, exact
true-original-deal expected-gain estimates, source replay results,
paired 95% uncertainty and exact paired discordant sign probability.
Require positive replicated physical improvement and credible
independent statistical evidence, plus original-source tests, before
considering promotion. If evidence is negative, do not promote.
True conditional expected dominance does not guarantee improvement
on finite individual physical cohorts.

## Prior evidence, not holdout

[H133 DEVELOPMENT](H133_COMPLETED_RESULTS.md):
360 fresh paired games, H126 86 versus challenger 91, 14 rescues/
9 regressions, p=0.405, modelled +0.6454 percentage points true
conditional expected value. This small development signal alone is
not proof; it motivates the **untouched** confirmation.

The independently verified H134 feasibility ceiling for the current
SIX opening is 40.56%; regardless of H135 result, substantial
early-stage rank depletion and late coordination headroom remain.

[Holdout workflow](.github/workflows/h135-independent-multistart-six.yml)
· [original source paired auditor](h133_multistart_six.py)
· [frozen mathematical proof](H133_MULTISTART_SIX_THEOREM.md).
