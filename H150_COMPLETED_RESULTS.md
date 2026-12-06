# H150 completed: rotating target sponsors destroy physical feasibility (2026-12-06 UTC)

**ALL SEVEN skeptical and original-source experimental jobs PASSED**: [GitHub Actions run 47613297513](https://github.com/udeudeude/solving-count-to-10/actions/runs/47613297513). The two disjoint 2,000-original-physical-deal cohorts for each of FOUR, FIVE and SIX (12,000 matched deals altogether) exactly audited the *omniscient physical two-round win ceiling* after the frozen champion opening versus H148 target-sponsor fanout openings. The offline oracle uses true residual private hands **only in the evaluator**, never inside a player's strategy. No hidden-hand communication is permissible in gameplay. Every sampled changed opening preserves own-hand selection, simultaneous attributable one-card play and unequal FOUR 8/8/7/7 hands. Source game independently replays sampled histories. The mathematical feasibility oracle exhaustively enumerates every possible remaining one-card play of actual residual hands. This is NOT a playable policy, and no new champion is claimed.

## Pooled matched physical feasibility ceilings

| STANDARD | Physical deals | Frozen champion opening | Two target sponsors | Three target sponsors | Two sponsors, last-copy guard |
|---|---:|---:|---:|---:|---:|
| FOUR | 4,000 | **2,959 (73.975%)** | 1,344 (33.600%) | 2,887 (72.175%) | 1,393 (34.825%) |
| FIVE | 4,000 | **2,294 (57.350%)** | 2,160 (54.000%) | 2,262 (56.550%) | 2,171 (54.275%) |
| SIX | 4,000 | **1,620 (40.500%)** | 1,382 (34.550%) | 1,569 (39.225%) | 1,387 (34.675%) |

**Physical feasibility deltas versus the *same deals' champion opening*:** FOUR two-sponsor **-40.375 percentage points**, three-sponsor **-1.800**, guarded two **-39.150**; FIVE two **-3.350**, three **-0.800**, guarded two **-3.075**; SIX two **-5.950**, three **-1.275**, guarded two **-5.825**. The negative three-sponsor deltas for FIVE/SIX are not themselves convincing evidence that the arm is worse: their paired discordances and two-sided exact sign probabilities are provided below.

### Paired feasible-deal exchanges and independent checks

Rescues mean the H148 opening remains physically winnable where the frozen opening would already be impossible; destroyed means the opposite. These are **offline possible wins**, not observed legal victories.

| STANDARD | Two sponsors: rescue/destroy | Three sponsors: rescue/destroy | Guarded two: rescue/destroy |
|---|---:|---:|---:|
| FOUR | 212 / 1,827 | 181 / 253 | 219 / 1,785 |
| FIVE | 489 / 623 | 345 / 377 | 488 / 611 |
| SIX | 486 / 724 | 470 / 521 | 486 / 719 |

Exploratory two-sided exact paired-binomial probabilities, **only for physical feasibility**: FOUR two-sponsor ≈3.45e-320, three-sponsor 0.00064, guarded ≈6.62e-305. FIVE two-sponsor ≈0.000065, three-sponsor ≈0.249, guarded ≈0.000230. SIX two-sponsor ≈8.21e-12, three-sponsor ≈0.112, guarded ≈2.03e-11. As the arms were jointly explored and mathematical oracle outcomes are not live win rates, these numbers are descriptive, not grounds for champion promotion.

### Irreversible rank exhaustion clarifies mechanism

The count of deals with a fully consumed *still needed* rank by the end of the opening:

| STANDARD | Champion opening | Two sponsors | Three sponsors | Guarded two |
|---|---:|---:|---:|---:|
| FOUR | 906 | **2,525** | 969 | 2,469 |
| FIVE | 1,438 | 1,512 | 1,433 | 1,499 |
| SIX | 2,348 | **2,594** | 2,404 | 2,589 |

The catastrophically smaller FOUR two-sponsor feasible ceiling (1,344 versus 2,959) reflects an actual degraded physical opening, not simply a weak anonymous endgame: public doomed-rank deals increase 1,619, and terminal physical feasibility falls by 1,615 across identical physical deals. SIX two-sponsor also irretrievably worsens its opening: +246 exhausted-rank deals, -238 feasible deals. Stronger terminal Bayesian inference cannot undo a spent third copy of a needed rank.

Three sponsors nearly preserve the physical ceilings for FIVE and SIX, but provide no independently confirmed improvement; that option might be worth studying only after fresh early-protocol design. The stringent impossibility conclusion applies specifically to **FOUR**: its two-sponsor opening physical ceiling (33.60%) is far below the confirmed incumbent's roughly 73.7% victory rate, so no terminal planner could make *that frozen opening* competitive on this matched cohort. For **FIVE/SIX**, the reduced ceilings of 54.00%/34.55% still exceed the incumbent champions' empirical win rates of roughly 43.5%/21.6%. An improved legal terminal might therefore still beat those champions, despite the demonstrated opening damage. We **do not** claim an impossibility theorem of beating the FIVE/SIX champions from this analysis.

## Independent cohort details

All six result rows are from successful workflow jobs, not estimates or combined different-seed champion rates:

| Variant / first seed | Champion feasible | Two | Three | Guarded two |
|---|---:|---:|---:|---:|
| FOUR / 918400000 | 1,478 | 651 | 1,436 | 680 |
| FOUR / 919400000 | 1,481 | 693 | 1,451 | 713 |
| FIVE / 918500000 | 1,172 | 1,103 | 1,133 | 1,108 |
| FIVE / 919500000 | 1,122 | 1,057 | 1,129 | 1,063 |
| SIX / 918600000 | 806 | 716 | 804 | 718 |
| SIX / 919600000 | 814 | 666 | 765 | 669 |

Public regression/rescue physical witnesses are printed by every job in its source log. Examples of **destroyed feasibility** under two-sponsor early deferral: FOUR seed 918400000; FIVE seed 919500003; SIX seed 918600004. Examples where two-sponsor opening genuinely *restores* feasibility: FIVE 918500000, SIX 918600001. Neither kind is a witness of an actual legal-player victory.

## Skeptical interpretation and research priorities

H149's exact initial-target occupancy model predicts ideal potential advantage for small sponsor sets under **all-holders broadcast**. H150 disproves the naive inference that ideal rank occupancy alone is a good objective for a full cooperative game. The *target coverage, finite hand length, future-rank survival and post-deal information* jointly determine the real outcome. H148's contemporaneous FOUR and FIVE actual complete games also find very poor results for two-sponsor systems. This reconciles theory and empirical failure, rather than dismissing the mathematical theorem or falsely promoting a weak new policy.

Suggested next experiment: a **nonblocking** target protocol that never prevents an otherwise unique target play unless a safe competing card exists and the historical policy's win possibility is provably preserved; or compute precise public policy-conditioned posterior for a **very conservative** three-sponsor change, then compare on development before any holdout. An exact public no-regression certificate may be more valuable than rank-owner designation. Do not reuse old H126/H141 posterior after altered public openings.

**Champions unchanged:** FOUR H129, FIVE H141, SIX H126; nine previous independently confirmed increments. This study establishes **negative, physically causal evidence against target-speaker scarcity** under the current design, not an improved game solution.
