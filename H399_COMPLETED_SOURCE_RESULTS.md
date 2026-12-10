# H399: FIVE two protocols pass developmental advancement gates (source verified)

2026-12-10. Original 30-card FIVE standard (six simultaneous one-card rounds).
Read [H396 preregistration](H396_FROZEN_FIVE_EARLY_WINDOW.md) and
[H398 preregistration](H398_FROZEN_FIVE_SHADOW_INSURANCE.md).
**Do not promote a new champion without larger fresh untouched holdout
and independent archival verification.**

## All four original simulation jobs passed

- [H396 source run 48544257149](https://github.com/udeudeude/solving-count-to-10/actions/runs/48544257149): skeptic and original 20403400000, 20403410000 all success, each 300 physical deals and independent full replay. H216 326/600, H396 correct-original-posterior 339/600, **13 rescues / zero regressions**, paired two-sided p **0.000244140625**; 4 and 9 rescues in separate blocks. H396 weak terminal 138/600, a severe negative control.
- [H398 source run 48544574474](https://github.com/udeudeude/solving-count-to-10/actions/runs/48544574474): skeptic and original 20403600000, 20403610000 all success. H216 308/600, H398 private-memory shadow 317/600, **9 rescues / zero regressions**, paired p **0.00390625**; 2 and 7 rescues in separate blocks. On exactly the same H398 600 deals H396 achieves 317/600 (11 rescues, 2 regressions versus H216), and H398 versus H396 has 2 rescues and 2 regressions (p=1).
- [H397 standalone independent archive audit 48544194038](https://github.com/udeudeude/solving-count-to-10/actions/runs/48544194038) SUCCESS after zero-key auditor correction, preserving original 60k early-window census and 1k H394 physical records.
- [H399 lossless archive](H399_VERIFIED_H396_H398_ORIGINAL_RECORDS.json): exact original source JSON with all four full per-seed flag streams, all source cohort counts and extra checks computed *independently* by JavaScript from the raw original byte flags. The added H399 independent Python/tamper audit workflow must pass separately; do not claim it yet.

Both **prespecified DEVELOPMENT gates** were met: both 300-game blocks positive and pooled paired p below 0.005. This is not enough to qualify champion against H216. No new physical holdouts are spent. FOUR H384 and SIX H196 unchanged; no THREE optimization.

## Interpretation and remaining doubts

H398 has a proof of pointwise nonregression on every old-H216-winning original deal (conditional on correct H390 necessity and perfect private recall). Actual source flags have no regressions in these 600 games. In contrast H396 showed 2 actual regressions on H398's fresh cohort even though it showed none on H396's own cohort. H398's one-bit shadow control trades **two rescued losses for avoidance of two regressions** on direct matched seeds, without improving the total success count. This is a design tradeoff, *not* proof that H398 beats H396.

H396 fifth-round Bayesian posterior is conditioned on its changed earlier opening and original whole 30-card dealing law. A mere good first-four-round schedule is not enough: the same opening with minimum-card fifth action lost more than thirty percentage points against H216. Our principal empirical mechanism remains the extra legal private forced fourth card and/or subsequent coherent Bayesian action, not a license to import stale posterior models.

New question: Will the no-regression shadow edge persist in the larger development replication H400? Replicate **both** independently with unchanged implementations and independent cohorts; do not tune or select on these small samples. An additional wild hypothesis is that preserving exact winner histories (pathwise behavioral refinement) is more valuable than marginally larger mean wins when carrying coordination protocols across group sizes. It must be tested separately, not assumed.
