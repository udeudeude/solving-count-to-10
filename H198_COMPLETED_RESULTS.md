# H198 completed: independent promotion of SIX H196 (2026-12-06)

Frozen BEFORE any 12,000 holdout observations: [H198 protocol](H198_SIX_FROZEN_HOLDOUT.md). Original SIX one-card physical engine; no private-opponent information or postdeal communications. [All three jobs PASS](https://github.com/udeudeude/solving-count-to-10/actions/runs/47703850947), including skeptical replay and two untouched independent 6,000-deal full-game cohorts. Baseline is the **frozen H126** `pre_h191_standard(6)`, not the moving champion registry.

| Original physical paired cohort | H126 wins | H196 wins | H196 rescues | H196 regressions | Gain | Exact paired p |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A seeds 1050600000..1050605999 | 1315 | 1355 | 236 | 196 | +40/6000 (+0.667 pp) | 0.06047662489 |
| B seeds 1051600000..1051605999 | 1260 | 1347 | 274 | 187 | +87/6000 (+1.450 pp) | 0.00005908124 |
| **Pooled disjoint 12,000** | **2575 (21.458%)** | **2702 (22.517%)** | **510** | **383** | **+127 (+1.0583 pp)** | **0.00002409873850** |

Pooled matched-normal 95% interval for the gain **+0.571 to +1.546 percentage points**, unadjusted descriptive interval; independent post-selection p gate was fixed at 0.01. The two cohort signs are both positive, pooled exact p is below the frozen 0.01 gate, and all three verification jobs completed successfully. **Promote H196 as SIX champion**, joining FOUR H189 and FIVE H188. Historical actual-win champion improvements rise from 13 to 14. No guaranteed-winning mathematical solution.

A 1094 / B 1102 histories changed. All altered histories (both arms) were independently replayed, and the unaltered subset was sampled for engine auditing. Rescue/regression witness seeds: A 1050600006 / 1050600066, B 1051600007 / 1051600014. Both policies have the identical H126 opening and preserve the physical original-deal posterior. No THREE computation.

**Necessary reproducibility repair on promotion:** freeze H126 in H198 evaluation and historical H194/H196/H126 source tests via `pre_h191_standard(6)`; otherwise moving `champion_standard(6)` silently changes the comparator and destroys replayability after promotion. H196 itself was already frozen internally. Mathematical conditional-score dominance at fixed public histories is distinct from the observed, independently confirmed full-game improvement.

See [H198 source](h198_six_holdout.py), [H196 implementation](h196_bidirectional_six.py), [post-promotion skepticism](test_h200_six_promotion.py).
