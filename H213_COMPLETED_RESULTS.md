# H213 completed: an intentionally imperfect signal saves cards, but still does not beat silence

**7 December 2026. All seven dedicated GitHub jobs PASS:** [H213 source + skeptical verification + six 1,000-deal original-game cohorts](https://github.com/udeudeude/solving-count-to-10/actions/runs/47755715764). Frozen [preregistration and exact seed families](H213_SOFT_SIGNAL_PROTOCOL.md) were committed before running. One-card original physical deck, independently checked unequal FOUR and equal FIVE/SIX hands, no after-deal discussion, attributable simultaneous play, independent source replay. A changed signal never alters the H186/H202 first-round rank-one claimant set. The skeptical job passed 13 tests. Full repository test suite is separately monitored.

Each of FOUR, FIVE, SIX used **two separately seeded 1,000-game cohorts**, totaling 6,000 distinct original physical deals and 24,000 four-arm opening simulations plus 24,000 original-engine full-game naive plays. Every strategy was tested on identical deals within its count.

## Primary measure: physically possible victory after the frozen opening

This is the independent offline *omniscient* upper bound for the remaining two rounds, **not** a decentralized win rate.

| STANDARD players, 2,000 deals per count | H202 no signaling | H209 always active odd | H213 duplicated only | H213 duplicated and high |
| --- | ---: | ---: | ---: | ---: |
| FOUR physical feasibility | **1,573** | 1,335 | 1,491 | 1,482 |
| FIVE physical feasibility | **1,301** | 1,198 | 1,273 | 1,279 |
| SIX physical feasibility | **917** | 856 | 896 | 899 |

The direction holds independently in BOTH cohorts per count:
- FOUR fixed **780/793**, active **682/653**, duplicate **738/753**, duplicate-high **735/747**.
- FIVE fixed **630/671**, active **585/613**, duplicate **623/650**, duplicate-high **625/654**.
- SIX fixed **460/457**, active **428/428**, duplicate **447/449**, duplicate-high **453/446**.

Independent exact two-sided paired binomial checks, original matched deals:

| Physical feasibility comparison | Rescued / regressed | Change per 2,000 | Exact p |
| --- | ---: | ---: | ---: |
| FOUR duplicate vs silent H202 | 105 / 187 | -4.10 percentage points | **1.84e-6** |
| FOUR duplicate vs hard H209 | 343 / 187 | +7.80 points | **1.19e-11** |
| FIVE duplicate vs silent H202 | 115 / 143 | -1.40 points | 0.09258 |
| FIVE duplicate vs hard H209 | 389 / 314 | +3.75 points | 0.00522 |
| FIVE duplicate-high vs hard H209 | 405 / 324 | +4.05 points | 0.00302 |
| SIX duplicate vs silent H202 | 79 / 100 | -1.05 points | 0.13472 |
| SIX duplicate vs hard H209 | 360 / 320 | +2.00 points | 0.13470 |

As expected, protecting locally duplicated cards generally salvages openings compared with full active parity, but it **never improved physical feasibility over the no-signal baseline** in either independently seeded cohort. FOUR's remaining physical degradation is strongly established even for the protected channel; FIVE/SIX effects versus silence are inconclusive, not positive. This is exploratory multiple-arm comparison, no family-corrected promotion testing.

## Information transmitted

After no one claims 1 on the first turn, the subsequent public decoder picks a true rank-one holder:

| Count | Zero-claim worlds | No signal | Always active parity | Soft duplicate | Soft duplicate-high |
| --- | ---: | ---: | ---: | ---: | ---: |
| FOUR | 201 | 201 | 201 | 201 | 201 |
| FIVE | 387 | 278 (71.8%) | 385 (99.5%) | 338 (87.3%) | 327 (84.5%) |
| SIX | 254 | 207 (81.5%) | 254 (100% in sample) | 218 (85.8%) | 215 (84.6%) |

FOUR has no missing outsider on a true zero-claim world, so claimant selection is trivial: signaling is pure resource diversion in this setting. FIVE/SIX percentages are sampling observations from these cohorts, not exact probabilities; H212 separately proves exact accuracy for full active parity only. H213's intentionally false bits may even mislead the shared decoder.

## Original-engine complete-game outcomes with the NAIVE ending

| Count, 2,000 | H202 fixed | H209 active | H213 duplicate | H213 duplicate-high |
| --- | ---: | ---: | ---: | ---: |
| FOUR actual wins | **1,473** | 1,181 | 1,388 | 1,368 |
| FIVE actual wins | **418** | 362 | 386 | 382 |
| SIX actual wins | **141** | 113 | 131 | 130 |

All naive H213 arms also lose numerically against no signal. FOUR duplicate vs H202: 110 rescued, 195 regressed, p=**1.30007e-6**; FIVE 81/113, p=0.02578; SIX 21/31, p=0.21161. Only FOUR's naive regression is strong under many-comparison skepticism. These naive endings are **NOT comparable to FOUR H189 / FIVE H188 / SIX H196 champions** and do not use a new changed-opening Bayesian posterior.

Reproducible loss/rescue witnesses from original logs: FOUR active physical loss 1301400002; FIVE duplicate physical rescue 1301500003, loss 1301500015; SIX duplicate physical rescue 1301600070, loss 1301600023; SIX duplicate-high rescues 1301600016, losses 1301600029. Preserve all seeds and per-cohort paired metrics in [source](h213_resource_limited_signal_standard.py).

## Mathematical safety statement and a limitation

**Proved local property:** If a selected collateral rank occurs at least twice in that player's original hand, playing ONE copy cannot extinguish the rank *in that same round*: at least one copy remains in the player's own hand. H213 uses this narrow invariant as the price limit on an intentional signal. This is not a certificate that an entire opening is physically winnable, since swapping away from H202 also preserves a different card and can change later public coordination. The held-out counterexamples establish this limitation empirically.

## Conclusion and unorthodox hypotheses

- H213-A deliberately imperfect signaling saves future physical options relative to H209: **supported strongly for FOUR, directionally FIVE/SIX, no proof of general stochastic dominance**.
- H213-B reduced information cost can outperform the existing silent baseline: **not supported** in any of six independent cohorts.
- H213-C high-only duplicate signals outperform unqualified duplicates: **not supported consistently**, especially FOUR.
- H213-D benefit interacts with player count: **observed**; destructive collateral cost is largest in FOUR, and H213's physical differences from H202 are smallest in SIX.
- New H214 hypothesis: instead of spending a card to encode *possession of a now-obsolete 1*, signal rank availability whose information is needed in the **final** coordination stage, perhaps through otherwise unavoidable duplicate-rank collateral. Compare actual original-game wins with whole-policy correctly conditioned posterior; do not begin a large new holdout without developmental evidence.

**No champion promotion:** FOUR H189, FIVE H188, SIX H196; fourteen previously confirmed real-game promotions. 100% research this cycle targeted FOUR/FIVE/SIX STANDARD, no THREE computations. Exact experimental numbers are reproducible in [passing Actions logs](https://github.com/udeudeude/solving-count-to-10/actions/runs/47755715764). The negative result is valuable: communication must be evaluated as a scarce physical resource, not merely by bit accuracy.
