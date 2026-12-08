# H292 completed: locally improved simultaneous rank-1/rank-2 opening fails to beat all three STANDARD champions

**2026-12-08. CLOSED, no promotion.** [Frozen before outcomes](H292_FROZEN_DUAL_RANK_OPENING.md) · [source](h292_dual_opening.py) · [six complete original-engine matched raw cohorts](H292_RAW_COHORTS.json) · [all seven separately passing GitHub jobs, including five skeptical original-engine tests](https://github.com/udeudeude/solving-count-to-10/actions/runs/48154466444).

## Independent genuine original-deck complete-game results

Every number below is actual one-card full-game victory count on the SAME 600 shuffled original deals within each player count (two independently seeded 300-deal blocks). The reference is H186's unchanged low-rank count charter using the SAME tail as H292, to disentangle opening gains from the unavoidably weakened non-Bayesian continuation. Champion is the real, independently held-out H262/H216/H196.

| STANDARD | Champion wins | H186 same-tail wins | H292 wins | H292 rescues / regressions vs champion | Exact two-sided paired p (vs champion) | H292 rescues / regressions vs H186 | Paired p (vs H186) |
|---|---:|---:|---:|---:|---:|---:|---:|
| FOUR | **481/600** | 430/600 | 436/600 | 43 / 88 | 0.00010469 **adverse** | 38 / 32 | 0.5504 |
| FIVE | **319/600** | 128/600 | 129/600 | 37 / 227 | 1.64518e-34 **adverse** | 59 / 58 | 1.0 |
| SIX | **142/600** | 54/600 | 46/600 | 23 / 119 | 8.27709e-17 **adverse** | 9 / 17 | 0.1686 |

**Uncertainty:** Approximate paired normal 95% confidence intervals for the *challenger minus champion* complete-game win-rate differences are FOUR **-7.50 percentage points** (approximately -11.19 to -3.81), FIVE **-31.67 points** (approximately -36.33 to -27.00), SIX **-16.00 points** (approximately -19.68 to -12.32). These are derived from the 600 paired ternary differences (+1 rescue, -1 regression, 0 concordant) per count; exact discordant-pair p-values are in the table above.

Separate 300-deal champion vs challenger blocks: FOUR 244:221 and 237:215; FIVE 166:70 and 153:59; SIX 78:25 and 64:21. For all counts both blocks were adverse. We do NOT commission untouched holdouts, because even the development gate is decisively failed. All six physical replay jobs and the five-test mathematical skepticism job passed. These are genuine outcomes, not posterior scores or illegal hindsight calendars.

## The striking disconnect: counting 1 and 2 earlier is not synonymous with winning

| STANDARD | Champion first round counts BOTH 1 and 2 | H292 first round counts BOTH 1 and 2 | Extra immediate successes | H292 real complete-game victory delta vs champion |
|---|---:|---:|---:|---:|
| FOUR | 256/600 | **323/600** | +67 | **-45/600** |
| FIVE | 229/600 | **303/600** | +74 | **-190/600** |
| SIX | 135/600 | **251/600** | +116 | **-96/600** |

**Additional asymmetric trade-off against the identical-tail H186 reference:** H292 increases the number of first turns counting both 1 and 2 by **+67 FOUR, +74 FIVE, +29 SIX** out of 600, but **reduces turns counting rank 1 uniquely at all** by **24 FOUR (439 vs 463), 13 FIVE (410 vs 423), and 17 SIX (370 vs 387)**. The joint-objective codebook is therefore explicitly giving up some successful first-rank openings to win more two-rank openings. This can be a serious resource and recovery cost, not merely a weaker later Bayesian continuation.

The expected single-round joint result from exact original-deck marginalized two-rank multiplicities is FOUR 6,458,564/D (54.3856%), FIVE 5,397,020/D (45.4467%), SIX 4,960,100/D (41.7675%), D=11,875,500 physical placements. Every fixed table's original-deck expectation was computed exactly, and all chosen tables were tested as coordinate-wise best responses. **Neither global codebook optimality nor improved complete-game outcomes is proved**. The original H196/H216/H262 terminal Bayesian posteriors could not legally be reused after the changed first round; H292 deliberately uses a correct own-hand/public-history non-Bayesian H186 continuation. The nearly null H292 vs SAME tail H186 results show the opening improvement did not materially help under that tail, independent of the severe champion gap.

### Physical retrospective failure and rescue witnesses

[Independent all-three-count original-engine failure atlas](h292_failure_atlas.py) · [passing 12-witness independent replay](https://github.com/udeudeude/solving-count-to-10/actions/runs/48155666907).

- FOUR seed **2036920129**: H186 and H262 WIN but H292 LOSES **despite uniquely playing both ranks 1 and 2 in round one**. H292 first plays (1,6,2,4) instead of (1,6,7,4), then exhausts all three rank-10 cards at public target 7 on turn 4 and ends stuck at 10.
- FOUR seed **2036920106**: H292 WINS and H186 loses. Playing rank2 first-turn prevented H186's subsequent rank8 extinction.
- FIVE seed **2037920100**: both comparator policies WIN and H292 LOSES despite all three playing unique rank1+2 in round one. H292 spends and irrecoverably exhausts rank10 at public target10 on turn5.
- FIVE seed **2037920101**: H292 WINS by counting both first-turn, avoiding H186/champion's subsequent rank2 extinction while target1.
- SIX seed **2038920186**: champion and H186 WIN, H292 LOSES after failing first-turn dual progress and extinguishing rank8 while targeting7.
- SIX seed **2038920155**: H292 WINS by counting both first-turn, rescuing games where both comparators extinguish rank3 while targeting3.

Hindsight inspection of the physical source deal was used ONLY after games finished for independent failure diagnosis, never inside H292's actual private callbacks.

## Verdict and next handoff

H292's sophisticated exact first-turn Bayesian-team codebook is a real local mathematical improvement but **not a playable champion improvement**. The powerful exact information reversal of H293 further warns that immediate counting progress and information transfer are different objectives; H294 is a separate majority-owner-yield test. New candidate priorities: (1) preserve real H196/H216/H262 winning-quality continuation by reconstructing its ORIGINAL deal posterior under any changed opening; (2) optimize an earlier public multi-round objective that directly rewards future rank survival and full victories, not merely first-turn 1+2; (3) compare TWO same-tail arms and live champion, freeze fresh seeds, require both-positive development and independent untouched holdouts. All 1,800 paired deals across three counts are DEVELOPMENT, never holdouts. ZERO three-player experiments. Champions remain FOUR H262, FIVE H216, SIX H196.
