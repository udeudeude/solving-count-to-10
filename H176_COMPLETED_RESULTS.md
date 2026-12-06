# H176 completed: selective SIX opening plus coherent Bayesian endgame

2026-12-06. [All three H176 source, skeptical and independent developmental jobs PASS](https://github.com/udeudeude/solving-count-to-10/actions/runs/47667456367). The full repository tests also passed on the post-H176 handoff commit [47667661474](https://github.com/udeudeude/solving-count-to-10/actions/runs/47667661474). Frozen source: [h176_selective_six.py](h176_selective_six.py); [protocol](H176_SELECTIVE_SIX_PROTOCOL.md); [rules and posterior tests](test_h176_selective_six.py).

H176 changes only the first player's first card, and only for a predetermined private own-hand feature: baseline H116 rank above 3, no rank 1, and a duplicated future rank. That player uses the highest singleton rank, if different. Every player uses the *same* public predeal commitment, then the complete altered opening history is incorporated into the TRUE 30-card original physical posterior at the fourth round. No postdeal conversation or hidden-opponent-card access is used by live policies. Each of the six players begins with five cards, one card per active player per round.

## Original-engine complete-game evidence

| Independent seed cohort | H126 champion wins | Selective first action with ordinary opening reference | Selective first action + correct public posterior | H126 feasible after opening | H176 feasible after opening |
| --- | ---: | ---: | ---: | ---: | ---: |
| 981600000, 600 deals | 144 | 119 | 145 | 254 | 255 |
| 982600000, 600 deals | 134 | 131 | 141 | 260 | 267 |
| **Total, 1200** | **278** | **250** | **286** | **514** | **522** |

H176 full coherent protocol vs H126: 21 paired actual victories rescued and 13 actual victories lost. Difference **+8/1200 = +0.667 percentage points**, approximate paired 95% confidence interval **-0.285 to +1.618 points**, exact two-sided paired binomial p=**0.229481**. Positive in both independent developmental blocks (+1,+7), but **NOT statistically persuasive** and **NOT a new champion**.

The same changed opening WITHOUT correctly recomputing the new conditional public endgame fell to 250 wins: 30 rescues, 58 regressions, -28/1200 = -2.333 points, exact paired p=0.0037465 against H126. Relative to this weak reference, recomputing the posterior was associated with 36 additional victories on the same 1200 deals. This comparison does NOT isolate pure inference as a causal effect because endgame algorithms differ, but it demonstrates that a selected opening by itself is insufficient.

The accounting identity is particularly striking: H176 full protocol has +8 actual wins **and +8 additional physically feasible openings**. H126 physically feasible but lost: 514-278=236; H176: 522-286=236. Hence observed gain **+8 = +8 feasible +0 net conversion**. This equality is an exact sample statement, not proof that a physical mechanism caused the individual wins. Different physical deals can be rescued and regressed.

## Legal trace audits and interventions

- Cohort 981600000: 65 private eligible hands, 62 actually changed first-seat first cards, 9 H176 exact rescues and 8 regressions; first witnessed exact rescue seed 981600012 and regression 981600013.
- Cohort 982600000: 65 eligible hands, 61 changed moves, 12 H176 exact rescues and 5 regressions; first rescue 982600053 and regression 982600128.
- 417 public prefixes fit the fixed 10,000-world exact planning cap, 768 were skipped by that planner (the residual games may end early). Its policy always uses a legal own-card reference fallback when capped. All development jobs checked first-three-round attributable public history against replay, feasibility upper bound, private legality, and independent source-game replay witnesses. Do not interpret planner cap counts as posterior success rates across all 1200 deals.

## Skeptical interpretation and next tests

The H174 ('high',0,1) group was selected by exploring multiple private strata; H176 is a legal new whole-protocol test on separate seed ranges, but its small positive sample does not independently validate the H174 subgroup hypothesis. SIX H126 therefore remains the champion, alongside FOUR H154 and FIVE H156. Historical independent champion improvements remain eleven.

**H177** [frozen](H177_H178_FROZEN_PROTOCOL.md): measure a counterintuitive informational effect. Even when the actual first action is unchanged, a public agreement about what one *would* have played with some OTHER private hand can change the posterior probability of the observed public history. Independently test changed and unchanged actual-opening strata; no result is claimed before jobs finish.

**H178** [frozen](H177_H178_FROZEN_PROTOCOL.md): the two H176-preregistered entirely untouched 4,000-deal original-game holdouts (start seeds 983600000 and 984600000). Require both cohorts positive, pooled exact paired p<0.01 and green skeptical checks to promote H176; otherwise retain H126. All code/results and negative witnesses preserved.
