# H214 completed: sacrificing local singletons is disastrous for physical winning capacity

**7 December 2026. [Frozen before outcome](H214_COLLATERAL_CHOICE_PROTOCOL.md), [source](h214_collateral_choice_standard.py), [independent tests](test_h214_collateral_choice_standard.py), [seven passing GitHub jobs](https://github.com/udeudeude/solving-count-to-10/actions/runs/47762951306).** Two independent n1,000 original-deal cohorts for EACH of FOUR/FIVE/SIX one-card STANDARD: 6,000 original physical deals, 36,000 paired arm evaluations. All six paired cohort jobs plus the source-engine/independent skeptical test job passed. Every alternate policy preserved the *exact first-round rank-one claimant set* of H202 and changed ONLY the first non-one collateral card; original attributable simultaneous moves and unequal FOUR 8/8/7/7 hand sizes audited. No THREE computation.

## Primary outcome: EXACT OFFLINE PHYSICAL WINS STILL POSSIBLE after the opening

Out of 2,000 same physical deals per count, pooled over independently seeded blocks; a full-information omniscient offline two-round feasibility oracle (never used to select a live card). **These are NOT actual decentralized wins and not comparisons to H189/H188/H196 champions.**

| Policy | FOUR feasible | FIVE feasible | SIX feasible |
|---|---:|---:|---:|
| H202 untouched | **1,586** | **1,296** | **884** |
| Locally duplicated low rank | 1,451 | 1,203 | 808 |
| Locally duplicated high rank | 1,334 | 1,214 | 833 |
| Locally singleton low rank | 1,227 | 910 | 624 |
| Locally singleton high rank | 1,166 | 804 | 474 |
| Seat-specific cyclic rank | 1,379 | 1,153 | 743 |

**EVERY one of the 15 count-by-intervention comparisons lost physical wins in BOTH independent seed cohorts.** The smallest pooled regression SIX duplicate-high is -2.55 percentage points, paired 288 rescues / 339 regressions, exact two-sided p=.04576: this is NOT strong after five-way multiplicity correction. The FOUR duplicate-low regression is -6.75 points, paired 194/329, p=3.83e-9. The most dramatic SIX singleton-high policy loses **410** physically winnable openings (a -20.5 point shift), paired 223 rescues / 633 regressions, p=3.44e-46. Both SIX blocks independently agree (-20.8, -20.2 points). The exact numerical evidence is from the passing workflow logs, not inferred from unrelated experiments.

## Secondary: ACTUAL COMPLETE GAMES with each policy's NON-BAYESIAN H202 continuation

| Policy | FOUR naive wins | FIVE naive wins | SIX naive wins |
|---|---:|---:|---:|
| H202 untouched | **1,510** | **428** | 135 |
| Duplicate low | 1,351 | 327 | 82 |
| Duplicate high | 1,198 | 305 | 75 |
| Singleton low | 1,116 | 225 | 73 |
| Singleton high | 1,013 | 403 | **163** |
| Seat diversity | 1,225 | 340 | 74 |

**Counterintuitive inversion:** SIX's singleton-high arm destroys nearly half the existing physically feasible wins yet obtains 163 naive actual wins versus 135 for H202. On identical deals, naive SIX singleton-high has 152 rescued victories and 124 regressions: observed +1.4 points but exact paired **p=.10395**, too uncertain and family-uncorrected to claim improvement. BOTH cohorts have positive raw naive differences (+4/1000 and +24/1000), but strong physical **negative** evidence precludes treating it as a general-purpose opening improvement. The original H202 baseline is not the H196 champion; the changed opening has no self-consistent exact initial-deal Bayesian posterior. Not a promotion, and no evidence this can beat H196. FIVE singleton-high has 403 vs428 naive wins; FOUR singleton-high 1013 vs1510.

This juxtaposition illustrates that a strategy can be catastrophically worse against the best POSSIBLE continuation while numerically better against a PARTICULAR weak continuation. Since a full-information feasible opening is only an upper bound, an observed naive-win improvement is not an improvement in the theoretical ceiling. The reverse is also possible: an opening can preserve more physically possible victories but fail to coordinate the ending.

## Independent cohort checks

- FOUR seeds 1311400000 and 1312400000: baseline physical 819/767; duplicate-low 741/710; singleton-high 580/586; naive baseline 775/735; singleton-high 505/508.
- FIVE seeds 1311500000 and 1312500000: baseline physical 635/661; duplicate-high 607/607; singleton-high 395/409; naive baseline 202/226; singleton-high 198/205.
- SIX seeds 1311600000 and 1312600000: baseline physical 454/430; duplicate-high 418/415; singleton-high 246/228; naive baseline 81/54; singleton-high 85/78.

First SIX singleton-high physically lost seed **1311600000** and physically rescued seed **1311600003** reproduce opposite counterfactuals. SIX duplicate-low physical rescue **1311600001** and regression **1311600004**; FOUR and FIVE witnesses printed in the same six passing logs. Source separate replay verifies original source transitions and public seat order.

## Unorthodox hypothesis ledger verdicts

- **H214-A, singletons can beat duplicates physically:** rejected for all measured count/block combinations. Every singleton variant is substantially worse than every duplicated variant by aggregate counts; NO independent paired head-to-head test was preregistered, so this is descriptive, not a standalone head-to-head significance claim.
- **H214-B, seat-rank diversification protects future ranks:** rejected versus unaltered H202 across all six blocks: FOUR -10.35, FIVE -7.15, SIX -7.05 points pooled.
- **H214-C, preferred discard multiplicity changes with group size:** effects vary materially in magnitude (e.g. singleton-high loss FOUR -21, FIVE -24.6, SIX -20.5 points), but no sign reversal in physical feasibility. Naive outcomes show a SIX-specific anomaly requiring separate confirmatory experiments, not an established interaction.
- **H214-D, actual naive victories and physical ceiling can diverge:** demonstrated in the paired SIX singleton-high data. The +28 observed naive victories is non-significant (p=.104), whereas -410 physical feasibility is strongly established (p=3.44e-46). This is a sharp caution against optimizing either surrogate independently.

**Next:** stop actively perturbing the physically competent H202 rank-one collateral just to encode information or steer group seat diversity. Examine later public-history-conditioned, non-sacrificial decisions and actual complete-game wins under their OWN correctly conditioned 30-card initial prior. Specifically, explore changing only the *last nonterminal choice* while preserving the entire opening, and test the matching champion-level Bayesian terminal rather than H202's naive continuation. Maintain untouched independent holdouts for any prospective FOUR/FIVE/SIX promotion. No transfer assumption from three-player.

**Champions unchanged:** FOUR H189, FIVE H188, SIX H196 (fourteen previously independent confirmed real-win promotions). Full repository-wide suite from H214 commit should be checked separately; seven H214 jobs are verified passing.
