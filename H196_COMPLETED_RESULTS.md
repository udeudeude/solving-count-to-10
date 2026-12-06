# H196 complete: bidirectional public posterior multistart improves expected score, inconclusive actual wins

[Three GitHub jobs PASSED](https://github.com/udeudeude/solving-count-to-10/actions/runs/47703109880), including original-engine skeptical tests and both independent 400-deal actual-game cohorts. Original one-card STANDARD SIX, 30-card physical deck, one public attributable play per seat per round, no opponent's current hidden hand observed. H126, historical H133/H194 forward five-start and H196 bidirectional five-start are compared on the same physical deals. All share IDENTICAL original three-round opening and original-physical Bayesian posterior.

| Full actual-game metric | A 1040600000 /400 | B 1041600000 /400 | Pooled /800 |
|---|---:|---:|---:|
| H126 champion wins | 83 | 101 | **184** |
| H194/H133 wins | 82 | 105 | **187** |
| H196 bidirectional wins | 84 | 107 | **191** |
| H196 vs H126 rescues | 18 | 21 | **39** |
| H196 vs H126 regressions | 17 | 15 | **32** |
| H196 vs H194 rescues / regressions | 4 / 2 | 4 / 2 | **8 / 4** |
| Eligible exact public-prefix posteriors | 129 | 129 | **258** |
| Strict conditional score gain H196 over H126 | 91 | 85 | **176** |
| Strict conditional score gain H196 over H194 | 40 | 36 | **76** |
| Avg exact expected score gain H196 over H126, pp of 400 | +0.98746249 | +0.97245575 | **+0.97995912** |
| Avg exact expected score gain H196 over H194, pp of 400 | +0.12941481 | +0.13415139 | **+0.13178310** |

Actual H196 vs H126 improvement **+7/800 = +0.875 percentage points**, paired two-sided exact p≈**0.47668779** (39/32): signs favorable in both independent development blocks but statistically inconclusive. Versus H194, +4/800 (+0.5 points), paired p≈0.3876953 (8/4). H194 vs H126 +3/800, paired p≈0.798 (32/29). **NO CHAMPION PROMOTION** on this development.

Skeptical witnesses: A first H196 rescue of H126 seed 1040600036; first regression seed 1040600034; strictly improved score vs H194 at 1040600017; B rescue of H126 1041600010, regression 1041600033; strict extra exact gain 1041600010. H196 rescues H194 at 1040600036 and 1041600036; loses H194 at 1040600136 and 1041600070.

Exact conditional posterior score dominates H126 and forward-only H194 by construction at every eligible shared history. This is a mathematical *conditional-expectation* property, **not a claim that every physical deal wins more often**, and the actual 800-deal measured gain is inconclusive. H196 combines preexisting forward and reverse coordinate update orders and existing H133 starts; no novel generic optimizer claimed. H197's restricted global first-round theorem is independent.

New [H198 frozen untouched 12,000-SIX-game confirmation protocol](H198_SIX_FROZEN_HOLDOUT.md) evaluates this promising but weak actual trend. Do not claim confirmation until BOTH independent new 6000-deal cohorts and skeptical replay pass. Current champions FOUR H189, FIVE H188, SIX H126, thirteen historical promotions.

[Source](h196_bidirectional_six.py), [skeptical](test_h196_bidirectional_six.py), [frozen pre-result protocol](H196_BIDIRECTIONAL_SIX_PROTOCOL.md).
