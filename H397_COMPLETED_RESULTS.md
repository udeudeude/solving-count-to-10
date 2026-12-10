# H397: independently verified H391 60,000-deal opportunity atlas and H394 1,000-game outcome audit

**Source status:** All six H391 original physical-game census jobs and skeptic passed [workflow 48526558051](https://github.com/udeudeude/solving-count-to-10/actions/runs/48526558051). H394 two 500-game original complete-game jobs and skeptic passed [workflow 48526989320](https://github.com/udeudeude/solving-count-to-10/actions/runs/48526989320). This H397 archive independently parses source job logs, bit-packs the actual per-deal binary flags losslessly, and recalculates totals rather than merely quoting the scripts' summaries. Independent tamper tests are in `test_h397_independent_archive.py`.

## H391, two new frozen 10,000-deal blocks for EACH primary count

| Event, original 20,000 per count | FOUR H262 early opening | FIVE H216 early opening | SIX H196 early opening |
| --- | ---: | ---: | ---: |
| Early already won before census cut | 2,406 | 462 | 18 |
| At least one private monopolized-window forced rank | 726 | 1,736 | 685 |
| Forced rank disagrees with champion choice | **56** | **846** | **1** |
| NOVEL forced disagreement beyond strict k=m saturation | **35** | **628** | **0** |
| Strict k=m changed action | 22 | 221 | 1 |
| Local scheduling impossible certificates | 14 | 40 | 9 |
| At least two needed ranks privately monopolized | 4,083 | 6,387 | 2,489 |

Important source reporting subtlety found by independent re-reading of raw binary flags: `won_before_cut_deals` was not incremented in the H391 source counters because the early-win branch `continue`s. The raw `won_before_cut` BINARY FLAGS still record these outcomes correctly, giving **2,406 FOUR / 462 FIVE / 18 SIX**, included here. All other event counters agree exactly with independently decoded raw binary flags. Denominator for every per-count table is ALL 20,000 originally dealt games, including early winners. For diagnoses conditional on reaching the checkpoint, use adjusted denominators 17,594 FOUR; 19,538 FIVE; 19,982 SIX.

**Strong five-player lead:** 628 novel forced-different opportunities per 20,000 (3.14% of all games) versus FOUR 35 (0.175%) and SIX zero. Difference is a *count of interventions*, not a measured victory improvement. The earliest FIVE novel witness is seed **20403000047**, seat 2 privately monopolizing ranks (4,5) at target 2. All 628 are locally necessary actions, but do not prove full-team feasibility; 40 other FIVE states are privately already impossible.

**SIX rejection:** despite 685 private forced certificates, only ONE differs from H196; H390/H391 necessity in this specific early-cut form cannot meaningfully alter SIX's existing actions, even though a different earlier protocol may still have value. SIX H196 retains championship.

## H394 fresh FOUR complete-game paired development, not H384 holdout

| Two independent 500-game blocks | Old H262 | H384 | H394 shadow |
| --- | ---: | ---: | ---: |
| 20403200000 | 388 | **398** | **398** |
| 20403210000 | 382 | **388** | **388** |
| Combined 1,000 | 770 | **786** | **786** |

Each candidate rescued **16 H262 losses and regressed on zero**, pooled exact matched two-sided p=3.0517578125e-5 versus the historical H262 control. **H394 and H384 winner flags agree on all 1,000 sampled deals**: H394 demonstrated **no empirical extra victory** over the now-qualified H384. The H394 pointwise mathematical nonregression theorem is separate; a theorem protecting H262 wins does not imply H394 is a better champion than H384.

## Follow-up

Promoted FOUR H384 was already justified by **H388's separate two untouched 3,000-deal blocks** and **the independently passing H392 tamper audit**. H397's H394 new data are development and never retrospectively merged into that championship holdout. With FIVE's large distinctive early-window opportunity, [H396 frozen original-deck conditional Bayesian FIVE trial](H396_FROZEN_FIVE_EARLY_WINDOW.md) provides the first proper changed-opening complete-game test. SIX needs a radically different cooperative information channel, not just this early private-window certificate.

No hidden-hand reads in acting policies. No THREE optimization or retroactive December 2–8 pilot rescore. All claims distinguish mathematical necessity, observed mechanisms and actual wins.
