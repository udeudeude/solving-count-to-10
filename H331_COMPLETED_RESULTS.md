# H331 SIX complete original-game results (9 December 2026)

[Source-pinned jobs](https://github.com/udeudeude/solving-count-to-10/actions/runs/48311987188) at commit `97f06f299ca06a233ddef91930f2fa4f7cbaef13`. Both frozen 300-deal paired SIX original 30-card physical-replay jobs **passed**; every game independently physically replayed, actual private terminal pair in correct original-conditioned posterior. The original third skeptical job failed because its Python test imported nonexistent `h331_minimal_mutation_six` rather than `h331_second_round_phase_six`. **The import was corrected and all nine skeptical/physical/rule tests subsequently PASSED** at [the source-pinned corrective run](https://github.com/udeudeude/solving-count-to-10/actions/runs/48324625035). The original two independently replayed 300-deal game jobs remain unchanged; the corrected test-only push properly SKIPPED costly historical paired-job reruns.

| Strategy | Complete wins / 600 paired original SIX deals |
|---|---:|
| H196 qualified champion | **133** |
| H317 duplicate/cyclic | 145 |
| H323 certificate | 154 |
| H326 pair | 159 |
| H328 minimal | 158 |
| H331 phase-aware | **146** |
| H331 identical-opening weak continuation | 29 |

H331 vs H196 rescued **98** incumbent defeats, regressed on **85** incumbent wins. Correct exact two-sided paired p **0.3750916224**: not significant, despite nominally winning both blocks (first H33179 vs H19667 with rescues50/regressions38, p=.24079; second H33167 vs H19666 with rescues48/regressions47, p=1). H331 did **not** meet the preregistered p<.005 promotion threshold. No untouched 3000-deal confirmation holdout consumed. SIX champion remains H196.

## Main failure anatomy

H331 first-round H317 opening left the second-round target exposed **zero times in 420/600**, and **twice in 180/600**. Phase-two one remaining copy was always uniquely claimed. In all H331 second rounds there were 414/600 target claims, hence 234/420=55.71% unique phase-zero claims on the *real H317-selected* original deals. This differs from the explicitly hypothetical H330 **44.66% uniform-slot null**. H331 actually changed round two vs H323 on 280/600 deals, so the intervention was reachable and active.

Physically viable necessary ranks remaining after round **two**: H331 419, H323 441, H326 441, H196 365. After round **three**: H331 237, H323 260, H326 269, H196 246 out of the same 600 paired physical deals. This is observational and not a causal effect decomposition. Stronger second-round claimant uniqueness does not establish improved survival of OTHER ranks or ultimate wins.

The correctly reconditioned fourth/fifth-turn Bayesian planner won H331 146 versus identical-opening weak 29, with 118 paired rescues and one regression, two-sided exact p 3.61e-34. This is evidence that correct original-prior reconstruction matters under altered openings, not a champion promotion.

Two source-verbatim cohort summaries including discordances, phase frequencies, stage survival, posterior cap coverage and explicit winning/regression seed witnesses are archived in [H331_RAW_COHORTS.json](H331_RAW_COHORTS.json).

**Conclusion:** H331 is an instructive negative/inconclusive championship result, not the expected universal phase-two victory mechanism. Next: isolate phase-two-only vs phase-zero-only effects prospectively with distinct posterior likelihoods and new seeds; explore all-count majority-quorum certificates (H332) without confusing safe local counting with game wins. Qualified FOUR H262, FIVE H216, SIX H196 unchanged. No three-player trials.
