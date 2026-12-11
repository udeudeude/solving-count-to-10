# H540: completed H537 original full-game cascade study with matched suffix

December 11, 2026. Prospectively frozen [H537](H537_FROZEN_CASCADE_WINDOW_FULL_GAME.md), subsequent transparent diagnosis and correction in the same charter. [**Seven original GitHub jobs successful**](https://github.com/udeudeude/solving-count-to-10/actions/runs/48888763968): skeptical tests plus **six genuinely fresh 300-original-deck paired full-game cohorts**. Original source commit [8417584](https://github.com/udeudeude/solving-count-to-10/commit/8417584ba64428633d3091db83d42f42c4e729c9). [All 45,000 original literal 0/1 metric bytes and job payloads](H540_CAPTURED_H537_ORIGINAL_FULL_GAMES.json) are independently re-counted per cohort (6 cohorts ×300 deals ×5 modes ×5 metrics). All 9 skeptical engine/experiment tests passed. No holdouts used, no THREE optimization.

**Important causal caveat:** H537's first source run failed intentionally because changed second-row histories made H384/H398/H196's original-policy-conditioned Bayesian posterior impossible for the real own hand. The amended experiment uses an identical **deliberately weak** lowest-useful continuation in all challenger arms after row two, and in a suffix_control retaining the original champion's first two rows. Compare interventions with suffix_control, **not** champion, to evaluate the second-row intervention itself. The champion retains its sophisticated suffix. Comparing raw candidate wins directly to champion confounds a major suffix change and cannot qualify an improvement.

## 600 actual complete-game outcomes per STANDARD count

| Count | Champion with authentic suffix | Same first 2 champion rows, weak suffix | Cascade intervention + weak suffix | Insurance + weak suffix | Strict insurance + weak suffix |
|---|---:|---:|---:|---:|---:|
| FOUR | **475** | 70 | 70 | 73 | 71 |
| FIVE | **301** | 37 | 36 | 31 | 34 |
| SIX | **143** | 23 | 23 | 18 | 22 |

Compared with identically weak suffix_control, FOUR insurance gained just **3/600**, with paired **3 rescues, zero regressions**, exact two-sided p=**0.25**, not significant. FOUR cascade tied with **2 rescues and 2 regressions**. FIVE insurance lost **6** wins relative to suffix_control (**1 rescue, 7 regressions**); SIX insurance lost **5** (**0 rescue, 5 regressions**). Neither contestant meets the frozen positive-both-block, paired p <0.005 gate. No new champion.

## First two-row progress and intervention frequency

| Count | Original champion second-row advance | Cascade advance | Insurance advance | Strict insurance advance | Total altered second-row actions (cascade/insurance/strict) |
|---|---:|---:|---:|---:|---|
| FOUR | 484 | 491 | 490 | 486 | 32 / 34 / 16 |
| FIVE | 419 | 422 | 423 | 422 | 18 / 80 / 31 |
| SIX | 442 | 447 | 449 | 448 | 21 / 80 / 33 |

The near-uniform increases in local progress without meaningful full-game wins reinforce prior H521/H533 warnings that count-through-next-rank is not a victory surrogate. More dramatically, the huge champion-to-weak-control losses quantify how much the later qualified coordinated continuation matters, not whether its posterior is correct for arbitrary changed histories.

## Reproducible skeptical verification

- Current H537 source and tests: [h537_cascade_window.py](h537_cascade_window.py), [test_h537_cascade_window.py](test_h537_cascade_window.py); each game independently replays actual original dealt hand, every attributed play, target and terminal round limit. Test run 7/7 passed.
- Every one of 45,000 source flag bytes was explicitly checked as binary and its sum matched each report. Exact paired matching is directly recoverable from archived flags.
- The surrogate samples **hypothetical** opponents only. It does not condition on original champion observation likelihood, and no actual other hand enters its live call. It therefore supplies no true Bayesian opponent posterior claim.
- H538 is a separate frozen [off-support-only fallback experiment](H538_FROZEN_OFF_SUPPORT_FULL_GAME.md) preserving the champion posterior wherever supported and featuring a sham identical to the champion. Its source completion must be independently checked, and even successes cannot qualify without fully reconditioned Bayesian continuation.

**Decision:** no promotion; full-game qualified champions remain FOUR H384, FIVE H398 and SIX H196. Next solve off-support posterior coherence correctly and target **multiple-turn** contingent role assignments, not crude higher second-row advancement. The seven-day pilot Dec2–8 is unaffected by postpilot results.
