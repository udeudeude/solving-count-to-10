# H229 completed: FOUR/FIVE/SIX private monopoly and horizon resource preservation (physical ceiling)

7 December 2026. [**FROZEN BEFORE RESULTS**](H229_FROZEN_PRIVATE_MONOPOLY_OPENING_PROTOCOL.md) | [legal original-standard source](h229_private_monopoly_opening.py) | [nine skeptical/source tests and six independent original-deal cohorts, ALL 7 JOBS PASS](https://github.com/udeudeude/solving-count-to-10/actions/runs/47840829515).

**Metric:** whether an *offline omniscient* joint selection could still count past 10 after each precommitted legal `CUT` opening. This is an **upper bound on the winning capacity of that particular opening, NOT actual victories**. No actual opponents' hands enter any live opening selection. Same physical deal is paired across all five arms, with two independent blocks per count.

## Results from 9,000 independently shuffled original physical deals

Each cell reports **physically possible / 3,000**, from two independent 1,500-deal blocks. Pooled matched exact two-sided probability compares the candidate's viability to the current count-specific champion opening. All 12 candidate/count tests use the frozen multiple-comparison cutoff p<0.00416 AND must favor the candidate in BOTH blocks.

| Opening rule | FOUR | FIVE | SIX |
|---|---:|---:|---:|
| **Current champion** H220 / H216 / H196 | **2451 (81.70%)** | **1939 (64.63%)** | **1200 (40.00%)** |
| Private monopoly -> obsolete | 2390 (-2.03pp; p=9.93e-9 adverse) | 1938 (-0.03pp; p=1.0) | **1265 (+2.17pp; p=1.213e-9)** |
| Private monopoly -> surplus future when needed | 2224 (-7.57pp; p=1.45e-23 adverse) | 1770 (-5.63pp; p=9.29e-23 adverse) | 1212 (+0.40pp; p=.647) |
| Protect *two surviving* future copies -> obsolete | 1733 (-23.93pp; p=1.79e-126 adverse) | 1919 (-0.67pp; p=.330) | **1316 (+3.87pp; p=2.634e-15)** |
| Future rank beyond current simultaneous chain -> obsolete | 2296 (-5.17pp; p=2.085e-15 adverse) | 1916 (-0.77pp; p=.0692) | 1199 (-0.03pp; p=1.0) |

Thus **TWO SIX-only candidates** pass the prospective multiple-comparison threshold, with strict improvement in both independent blocks:

- SIX `monopoly_obsolete`: H196 591/609, challenger 621/644, cohort gains +30/+35 of 1500; pooled **91 paired viability rescues vs 26 losses**. Publicly extinct necessary ranks across the two cohorts decrease from champion **899+886=1785** to **866+845=1711**.
- SIX `two_copy_obsolete`: H196 591/609, challenger 641/675, cohort gains +50/+66 of 1500; pooled **169 rescues vs 53 losses**. Publicly extinct needed ranks decrease to **842+811=1653**.

By contrast FOUR's `two_copy_obsolete` reduces feasible openings by a disastrous **718 / 3000 = 23.93 percentage points**, with 140 rescues versus 858 regressions, showing that a SIX-specific successful intervention **must not be transferred blindly**. FIVE's `monopoly_obsolete` is virtually neutral, and all its tested alternatives are inconclusive or harmful. The naive `monopoly_surplus` changes so many decisions that it creates substantial losses for FOUR/FIVE, and it does not significantly help SIX. The scheduling-horizon proof does not imply a better policy: `far_future_obsolete` is sharply adverse for FOUR, mildly negative for FIVE, neutral for SIX.

## Independent block evidence and examples

FOUR original 8/8/7/7 blocks 1601400000 and 1602400000, champion 1226/1225, monopoly 1184/1206, two-copy 873/860. FIVE 6x5 blocks 1601500000 and 1602500000, champion 986/953, monopoly 987/951, two-copy 981/938. SIX 5x6 blocks 1601600000 and 1602600000, champion 591/609, monopoly 621/644, two-copy 641/675.

SIX `two_copy_obsolete` first physical-ceiling rescues at seeds **1601600030**, **1602600011**; counterexamples **1601600034**, **1602600069**. SIX monopoly rescues **1601600042**, **1602600011**; counterexamples **1601600000**, **1602600220**. FOUR two-copy harms at **1601400007**, **1602400000** but rescues at **1601400005**, **1602400048**. Thus no pointwise weak-dominance claim is allowed.

## Skeptical audits and interpretation

The GitHub [H229 seven-job workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/47840829515) PASS includes 9 unit tests: FOUR/FIVE/SIX 30-card deck and short-hand conventions, original one card per attributable active seat, independent original source replay of every audited complete game, physically legal selections, exact own-hand private monopoly certificate, sharp one-turn capacity boundary, and rejection of unregistered seed blocks. Every experiment verifies original hands, source actions on audited examples, and that a publicly extinct future rank never falsely appears feasible. Each complete-game auditor only diagnoses and validates, never supplies private information to a live decision.

**Significance interpretation:** these are paired finite-sample original-game *physical opening-ceiling* improvements, not actual victory improvements. The result changes research priority toward a SIX posterior **conditioned on H229's specific changed opening**. It would be invalid to use H196's unchanged-opening likelihood, and simply calling its fallback after a changed opening does not establish performance. A prospective H230 full-game test should compare BOTH SIX candidates with the unmodified frozen H196, using new unexamined seed families, independent physical replay, separate cohorts and paired probabilities, followed by another untouched large holdout only if developmental outcomes pass a frozen gate. FOUR stays H220, FIVE stays H216, SIX stays H196 as champions pending true-win confirmation. THREE receives no computation.

**Research inference, not proof:** six simultaneous players can afford more cautious obsolete substitutions without suppressing progress in the same way four players do. This is plausible but not established causally; relative opening rank extinction and alternative cards may account for the reversal. The observed reversal is robust within the frozen tested seeds but should not be generalized beyond the tested physical-deal distribution without further work.
