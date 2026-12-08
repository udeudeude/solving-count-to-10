# H266 COMPLETED: public nominees can predict private rank holders, but can consume their future

Date: 2026-12-08. [Frozen before new cohorts](H266_FROZEN_NOMINATOR_CENSUS.md) · [code](h266_public_nominator_census.py) · [skeptical tests](test_h266_public_nominator_census.py) · [all six original cohort payloads](H266_RAW_COHORTS.json) · [all seven jobs PASSED](https://github.com/udeudeude/solving-count-to-10/actions/runs/48010896407).

**1,900 complete original 30-card, one-card-per-active-seat games**: FOUR H262 410/500 victories; FIVE H216 368/700; SIX H196 140/700. All were independently replayed. These are **incumbent control outcomes**, not any new policy's wins. In each qualifying original public third-last history, the auditor reconstructed the *original physical hands after dealing* only AFTER source gameplay. Ten publicly computable nominee formulas were then compared by replacing only the one imminent simultaneous round's plays, keeping other choices fixed. The resulting immediate count/resource measures are retrospective physical counterfactuals and **must not be interpreted as complete-game victories**.

## Original-deal public trigger census

Eligibility: precisely one current-target copy previously publicly spent, hence two left, third-last round index FIVE 3, SIX 2, FOUR 5. No hidden cards are used to decide whether a public trigger occurs.

| Players | Original games | Triggers | Champion defeats among triggers | Classic rotating nominee actually holds target | Rotate **one seat ahead** holds target | Seat with fewest publicly exposed >target ranks holds target |
|---|---:|---:|---:|---:|---:|---:|
| FOUR | 500 | 133 | 24 | 43/133 | **85/133** | 57/133 |
| FIVE | 700 | 224 | 96 | 138/224 | **156/224** | 120/224 |
| SIX | 700 | 173 | 138 | 82/173 | 71/173 | **91/173** |

Even before actual-game testing, the best public nominee differs by player count. The incumbent's public choices are informative: a uniformly random seat would be a holder of either of the two remaining target copies with probability **at most 2/n** conditional on any allocation. FIVE rotate-next holds target in 69.6% of triggered histories versus that policy-blind upper bound of 40%; SIX least-exposed holds in 52.6% versus 33.3%. This is observed correlation between opening behavior, publicly seen ranks and actual residual hands, not a mathematical guaranteed win or calibrated Bayesian posterior.

## Crucial missing ingredient: cost to future ranks

Each count in the next table compares the exact **one-round shadow change** to the actual champion round, with every other contemporaneous champion choice fixed. `Gain/loss` describes **immediate count reached**, not final win/loss.

| Players, nominee | Immediate gains | Immediate harms | Forced nonowner successor-rank substitutions | Gains/harms specifically among champion defeats |
|---|---:|---:|---:|---:|
| FOUR classic rotate | 22 | 61 | 36 | 3 / 8 |
| FOUR rotate-next | **31** | **27** | **28** | **14 / 1** |
| FIVE classic rotate | 30 | 46 | 71 | 30 / 11 |
| FIVE rotate-next | **80** | 76 | 87 | **49 / 22** |
| SIX classic rotate | 26 | 50 | 86 | 26 / 38 |
| SIX rotate-next | 34 | **70** | 81 | 31 / **51** |
| SIX least future-exposed | **37** | 50 | **72** | **35 / 34** |

The unexpected discovery is **variant dependence**: moving the rank owner one seat forward looks substantially more promising for FOUR than FIVE and is actively dubious for SIX, where a role based on *publicly visible conservation of future ranks* outperforms both simple rotations in ownership, rescue-associated immediate count improvements and forced successor expenditure. This is an **observational** candidate for SIX, not yet a whole-game strategy. H267's FOUR-free FIVE/SIX rotate-next candidate was frozen before H266 SIX returned, so the adverse SIX retrospective evidence cannot be used to rewrite H267 after seeing it.

## Exact mathematical guarantee and limitations

For FIVE and SIX at the third-last round, each hand still has three cards. With one of three target copies already spent, at most two survive. If the publicly nominated player owns target and plays it, each nonowner target holder has some non-target alternative; the resulting number of plays of target is exactly one. The independent theorem checks exhaust two surviving copies across seats, and the shadow engine independently checks it for all original observations.

For FOUR, remaining capacities 3,3,2,2 can leave a nonowner with exactly two identical target cards and no alternative when the nominee has no target. Thus the “target absent when nominee absent” part of the FIVE/SIX statement need not hold in FOUR. A nominated actual holder still guarantees unique target play. All assignments are checked for original physicality; do not transport FIVE/SIX conclusion beyond its stated conditions.

No new actual champion: **FOUR H262, FIVE H216, SIX H196**. Witness seeds and 10-mode full per-cohort counters are archived in [raw results](H266_RAW_COHORTS.json). H267 now tests a genuinely *live*, changed-policy Bayesian FIVE/SIX rotate-next variant on new independently frozen 2x400-game cohorts. SIX's alternative **least-future-exposed nominee** merits a separately preregistered contender after H267, conditioned on the correct original-deal opening. Untouched holdouts are mandatory before a promotion; none of these H266 seed blocks may be relabeled.
