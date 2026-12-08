# H272 COMPLETE: two publicly authorized rank claimants lose to FIVE and do not improve SIX

**Verified:** 8 December 2026, original frozen candidate at commit c3b592489638c8b0e7b897e6f9a3de2362f30bb1. [Five successful jobs and 13 independent tests](https://github.com/udeudeude/solving-count-to-10/actions/runs/48050197630). Raw per-cohort source outputs archived in [H272_RAW_COHORTS.json](H272_RAW_COHORTS.json). All 1,600 games use the original thirty-card triple-rank deal, one card per active player, independent physical replay, and only public attributed and own-hand inputs. Four-player H262 audit passed; zero THREE computation.

| Players | Cohort seed | Champion wins | H272 wins | Paired rescues / regressions | Matched two-sided p |
|---|---:|---:|---:|---:|---:|
| FIVE | 1921500000 | 211/400 | 201/400 | 15 / 25 | 0.15386 |
| FIVE | 1922500000 | 209/400 | 194/400 | 16 / 31 | 0.03999 |
| SIX | 1921600000 | 107/400 | 102/400 | 7 / 12 | 0.35928 |
| SIX | 1922600000 | 93/400 | 94/400 | 12 / 11 | 1.00000 |

**Pooled FIVE: H216 420/800 vs H272 395/800, 31 genuine rescues / 56 regressions, exact paired p=0.0096732185 (adverse).** Effect -3.125 percentage points; approximate paired 95% interval -5.40 to -0.85 points. Both blocks adverse, prespecified candidate-advancement criterion fails.

**Pooled SIX: H196 200/800 vs H272 196/800, 19 rescues / 23 regressions, exact paired p=0.6439689564.** Effect -0.5 points; approximate paired interval -2.09 to +1.09 points. First block adverse, second +1; fails both-block-positive criterion and p<0.005. No new champion and no holdout.

## Observed collision hazard is substantially above the uniform slot model

At the *same publicly qualifying round* where H272's two nominated claimants would act, source and challenger have the same prefix. Exactly one of three copies of target t was previously public, so if both nominated seats privately held t, each would play t, necessarily exhausting its last two copies in an immediate fatal duplicate collision. This joint physical occupancy was **38/252 = 15.08% for FIVE** and **19/197 = 9.64% for SIX**. By contrast the H272 deliberately policy-blind *uniform residual-slot* model predicted **9/105 = 8.57%** and **9/153 = 5.88%**, respectively. Ratios 1.76 and 1.64. Public-history selection and changed distributions make the uniform risk model optimistic; the observed rates are descriptive frequencies under the incumbent's early play, NOT posterior probabilities for arbitrary future public histories. Exploratory one-sample exact binomial tests versus these stylized null rates produce p=0.00065 FIVE and p=0.0327 SIX, but the idealized null and sample selection make them unsuitable as a decisive causal claim.

**Failure examples:** FIVE regressions at seeds 1921500004 and 1922500009, rescues at 1921500021 and 1922500003. SIX regressions at 1921600030 and 1922600014, rescues at 1921600042 and 1922600004. These are full-game physically replayed discordances, not retrospective improvements.

**Interpretation:** locally Pareto-efficient target coverage in a uniform slot model does NOT imply that authorizing a second claimant improves actual game wins. Converting the local risk into a whole-game action must condition on rank-revealing public history and opportunity costs. A possible next experiment is a new, independently frozen public-nominator pair-risk census across 4/5/6 before attempting an adapted whole-game policy. Do not tune or promote H272 by reusing its development seeds.

**Champions unchanged:** FOUR H262, FIVE H216, SIX H196.
