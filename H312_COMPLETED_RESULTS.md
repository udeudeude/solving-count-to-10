# H312 CLOSED: FIVE private/public mosaic fails champion gate (2026-12-09)

## Prospective original-game evidence

[Pre-outcome frozen protocol](H312_FROZEN_FIVE_MOSAIC.md) | [Four literal source job records and pooled calculations](H312_RAW_COHORTS.json) | [all five independent jobs succeeded](https://github.com/udeudeude/solving-count-to-10/actions/runs/48228412514) | [implementation](h312_private_mosaic_five.py) | [skeptic](test_h312_private_mosaic_five.py).

The original STANDARD five-player 30-card game uses exactly one private physical card per active seat, five equal six-card hands, simultaneous and publicly attributable revealed actions, no postdeal discussion. Two separately frozen 300-deal blocks for each of two privately executable policies have fully passed independent physical replay and posterior compatibility tests.

| Mode / seed | H216 champion | H302 reference | H312 coherent | Same H312 opening, weak final | H312 rescues / regressions versus H216 |
|---|---:|---:|---:|---:|---:|
| Concentrated 2601150500 | 161 | 151 | 154 | 71 | 17 / 24 |
| Concentrated 2602150500 | 157 | 161 | 148 | 62 | 18 / 27 |
| **Concentrated pooled /600** | **318** | 312 | **302** | 133 | **35 / 51**; exact paired p = **0.105225** |
| Dispersed 2601150500 | 161 | 151 | 141 | 58 | 41 / 61 |
| Dispersed 2602150500 | 157 | 161 | 146 | 53 | 53 / 64 |
| **Dispersed pooled /600** | **318** | 312 | **287** | 111 | **94 / 125**; exact paired p = **0.042395** |

The pooled exact two-sided paired probability for concentrated versus H302 is 0.534662 (100 rescues / 110 regressions); dispersed versus H302 is 0.011456 (33 / 58). Distinct and dependent modes must not be post hoc selected from the same research deals. Neither mode won more games than champion H216 in either block; both fail the prospectively frozen requirement for *both* blocks positive and multiplicity-corrected pooled p < 0.005, regardless of the nominal p for the dispersed decline. Thus **NO new FIVE champion**, no untouched promotion holdouts spent.

## More robust mechanistic result

The full original-deck opening-conditioned Bayesian continuation substantially improves over its **identical opening** with a weak continuation. Concentrated H312 302 versus weak 133, paired 176 rescues / 7 regressions (p = 2.06e-43); dispersed H312 287 versus weak 111, paired 183 / 7 (p = 2.10e-45). This is a verified *within-opening* gain, not a gain against H216. Among 600 deals per mode, exact optimizer was eligible in 337 concentrated and 381 dispersed cases, with strictly favorable posterior objective in 313 and 361. One dispersed case exceeded the frozen 5,000-world complexity cap; concentrated none. Distinct first-round moves versus H216 occurred on 148 concentrated and 483 dispersed deals; public-prefix differences through fourth round were 198 and 486. This confirms that codebook differences are material but not productive.

## Failure and rescue witnesses

The following are original physically replayed *development* deals, never holdouts:
- Concentrated seed **2601150508** rescues H216; **2601150513** regresses. Second block **2602150526** rescues; **2602150501** regresses.
- Dispersed seed **2601150514** rescues H216; **2601150500** regresses. Second block **2602150502** rescues; **2602150500** regresses.

## Interpretation and handoff

H308's forbidden hindsight union is not achieved by any of H310/H312's legal independently chosen private codebook mosaics. The legal mixing approach and exact reconditioned terminal reasoning are useful infrastructure, but neither candidate passes the actual complete-game championship gate. Pursue a *new* cross-count protocol which explicitly prices immediate progress against full-rank extinction, with correct changed-opening beliefs, rather than another early local objective or a hindsight selector. At first read current README, RECURRING_RESEARCH, RESEARCH_LOG and one-card engine; H312 is CLOSED. Champions remain FOUR H262 / FIVE H216 / SIX H196. Research allocation was entirely FIVE in this closeout, no THREE work. Seven-day pilot assessment continues to emphasize independently confirmed victory gains and actual mathematical insight, not green workflow counts.
