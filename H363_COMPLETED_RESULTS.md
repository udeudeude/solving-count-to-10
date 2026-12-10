# H363 CLOSED: rank-five shield versus high-card rhythm in real six-player games

**9 December 2026, verified on GitHub Actions; retrospective report after preregistration.** [Frozen policy, rules and gate](H363_FROZEN_FACTORIAL_FIFTH_RANK_SIX.md), [literal independent source cohorts, paired statistics and failure witnesses](H363_RAW_SOURCE_AND_POOLED.json), [passing full physical-source run](https://github.com/udeudeude/solving-count-to-10/actions/runs/48439732795), [passing exact standalone opening audit](https://github.com/udeudeude/solving-count-to-10/actions/runs/48439958643).

## Legal complete-game outcome, two separately frozen 300-deal blocks

All **600** original 30-card SIX physical games use five rounds, one card from each of six hands per round, simultaneous face-up publicly attributable plays; no post-deal communication or revealed hidden hands. The original policy-specific Bayesian posterior is reconstructed separately for each changed first-turn chart. Every game is independently replayed, both test jobs and all physical-game jobs passed, and the duplicated separate workflow run reproduced both cohort records *bit-for-bit*. Untouched championship holdouts were never used.

| Arm | 18161000000 block (300) | 18162000000 block (300) | Pooled wins /600 |
| --- | ---: | ---: | ---: |
| Qualified H196 | 56 | 69 | **125 (20.83%)** |
| H363 00 unprotected rank5 / OLD cycle (H358 endpoint) | 59 | 57 | 116 (19.33%) |
| H363 01 unprotected rank5 / NEW cycle | 64 | 59 | 123 (20.50%) |
| H363 10 protected rank5 / OLD cycle | 54 | 53 | 107 (17.83%) |
| H363 11 protected rank5 / NEW cycle (H360 endpoint) | 59 | 61 | 120 (20.00%) |

Pooled EXACT two-sided paired comparisons to H196: 00 rescues82/regressions91, **p=.54316**; 01 96/98, **p=.94279**; 10 80/98, **p=.20246**; 11 92/97, **p=.77117**. None exceeds H196 in both blocks, and no arm satisfies the prospectively frozen pooled p<.0025 promotion gate. There is **NO new qualified SIX champion**.

## Identifiable factorial effects on full-game victory

Matched physical decks, binary game-win contrast computed on each original deal *before pooling*. These are causal effects **of these specific policy interventions in the simulator**, not estimates of universal information-theoretic optimality.

| Effect | Mean percentage points | Approximate paired 95% interval |
| --- | ---: | ---: |
| Rank-five protection, averaging high-cycle choices | **-1.00** | -3.13 to +1.13 |
| NEW instead of OLD high cycle, averaging protection | **+1.67** | -1.15 to +4.49 |
| Non-additive interaction (difference of differences) | **+1.00** | -2.61 to +4.61 |

All intervals overlap zero. The NEW-cycle main effect is **+1.667 percentage points independently in each 300-game block**, but its pooled uncertainty still includes harm. This cleanly resolves the earlier confounding: H360 minus H358 cannot be credited to rank-five shielding, and a modest positive cycle effect is merely an inconclusive empirical estimate.

## Counterintuitive opening versus complete-game mismatch

Independent exact physical marginal census [H363 opening theorem](H363_INDEPENDENT_OPENING_RESULTS.md) shows that shielding rank5 actually **increases** its expected first-row play count, from 0.523683 to 0.558861 per six-player deal in the OLD-cycle contrast, but prevents three copies from appearing at once. In a separate 20,000-original-deal physical opening study, the first-row through5 count improved from **714 unprotected OLD to 933 protected OLD**, and from **568 unprotected NEW to 933 protected NEW**. These opening improvements are real and independently source-verified, but **they did not cause a verified complete-game win-rate improvement** with the tested later-round strategies.

First rank1 singleton in H363 arms was **363/600** versus H196 **276/600**; all H363 arms had first-round through4 **62/600** vs H196 **49/600**. Yet by after round3 a not-yet-counted necessary rank had irretrievably spent all three copies in **H196 348, H363 00 368, 01 359, 10 372, 11 358** games. This is an observational diagnostic, not individual causal attribution of loss.

## Witnesses and independent audit

Specific reproducible failures vs H196: H363 01 regression seed **18161000018** and rescue **18161000002**; H363 10 regression **18162000002** and rescue **18162000016**; H363 11 regression **18161000023** and rescue **18161000000**. Whole paired source outcomes, first witnesses for every comparison, exact p values, per-block summaries and separately pooled factorial raw sums are preserved in [H363_RAW_SOURCE_AND_POOLED.json](H363_RAW_SOURCE_AND_POOLED.json).

The independent job executed `test_standard_four_five_six` plus `test_h363_factorial_rank_five_six` (original physical legal one-card rules; exhaustive private-five-card hands and endpoint equivalences; no hidden-hand leakage; policy-conditioned exact public posterior support). Exact H363 first-row independent audit also passed, and two separate full-cohort workflows had identical outputs, ruling out a one-job transient result. This is **empirical rejection of these four candidates as promoted champions**, not a mathematical impossibility proof for shielding or rotating ownership.

## Forward research judgment

Stop repeating tiny six-player rank-one-through-five opening charts as if they were whole-game optimization. Study FIVE and FOUR earlier/middle-game decision support where H336 identified different remaining oracle headroom; test genuinely live-own-hand and public-history-based protocols with independently recomputed original-deck posteriors. Keep unorthodox idea **of deliberately using more high-rank cards early to prevent late rank death**, but require complete-game paired evidence. Qualified FOUR H262 (seven full rounds), FIVE H216 (six rounds), SIX H196 (five rounds) remain untouched.
