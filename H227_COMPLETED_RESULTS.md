# H227 completed: unbiased sampled belief, NO observed actual-win improvement

Date: 2026-12-07. [Prospective protocol](H227_FROZEN_SAMPLED_CAP_PROTOCOL.md), [original-game source](h227_weighted_sample_six.py), [source tests](test_h227_weighted_sample_six.py), [all 3 workflow jobs PASS](https://github.com/udeudeude/solving-count-to-10/actions/runs/47820408581).

Two independently seeded cohorts of 400 original SIX STANDARD deals, exactly one attributable card per active seat per round; actual hands (5 each) shuffled from three copies each of ranks 1–10. Every played trace independently replayed and candidate's first three rounds identical to H196. Original 30-card posterior weights independently matched to the exact physical enumerator. Candidate changed ONLY capped, still-viable final-round states.

| Cohort starting seed | H196 real wins | H227 real wins | Rescues | Regressions | Capped | Alternative codebook selected |
|---|---:|---:|---:|---:|---:|---:|
| 1581600000 | 101/400 | 102/400 | 2 | 1 | 34 | 10 |
| 1582600000 | 85/400 | 84/400 | 2 | 3 | 36 | 15 |
| **Pooled** | **186/800** | **186/800** | **4** | **4** | **70** | **25** |

Pooled net actual-win difference = **0/800 = 0.00 percentage points**, two-sided exact paired binomial p=**1.000**. Approximate paired 95% confidence margin is +/-0.69 percentage points on the all-deal difference, but the 70 capped deals are too few for a useful capped-only uncertainty interval. Capped positions: H196 wins 8+17=25 versus H227 9+16=25; only the capped subgroup can differ. The other 730 original games had identical full histories. Rescue seed witnesses 1581600077 and 1582600146; regression witnesses 1581600379 and 1582600064.

**A useful negative discovery:** On independent *internal sampled posterior validation*, selectable codebooks scored 16,018 versus baseline 15,037 (cohort A aggregates), and 24,343 versus 23,116 (cohort B aggregates); +2,208 favorable sampled outcomes across 70*1,536 validation draws, but these were **selected** from multiple candidates and are not untouched physical evidence. The selection-induced optimistic estimate did not transfer to wins. Of 70 capped states, only 25 selected an alternative at all; each real success and failure remains rare. Increasing the number of hypothetical posterior samples alone has no demonstrated advantage.

**Decision:** Prospective gate BOTH cohorts positive and p<0.01 FAILED. Do not promote or spend independent confirmation holdouts. Champions remain FOUR H220 / FIVE H216 / SIX H196. Target SIX's bigger exact-eligible recoverable gap or the early physical rank-extinction bottleneck. THREE computation zero. Mathematical correctness of the original-physical integer sampler is distinct from statistical null effect on actual victories.
