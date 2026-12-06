# H174 completed: SIX private-hand strata and actual decentralized wins

2026-12-06. All 3 dedicated H174 skeptical and original-game jobs passed: https://github.com/udeudeude/solving-count-to-10/actions/runs/47666586376 . Two independent 500-deal cohorts with seeds 977400000 and 978400000. Source code h174_conditional_conversion_six.py and skeptical tests test_h174_conditional_conversion_six.py reproduce the experiment. All live policies were full-game, legal, preagreed one-card STANDARD SIX strategies, each seat holding five of the thirty physical cards and seeing only its own hand plus public attributable play; no discussion or hand reveals once dealt. Offline true-hand feasibility analysis never informed actions. FOUR/FIVE are covered separately in H175_COMPLETED_RESULTS.md; no THREE computation.

## Matched original-game outcomes

| Cohort (500) | H126 actual wins | H172 learned exact actual | H172 far exact actual | H126 feasible | Learned feasible | Far feasible |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A | 97 | 101 | 96 | 201 | 205 | 193 |
| B | 99 | 119 | 110 | 195 | 196 | 197 |
| **Total 1000** | **196** | **220** | **206** | **396** | **401** | **390** |

Learned versus H126: 118 matched rescued wins, 94 regressions, +24/1000 = **+2.40 percentage points**, approximate paired 95% confidence interval **-0.45 to +5.25 points**, exact unadjusted paired two-sided p=**0.11398**. Far: 104 rescued, 94 regressed, +1.00 point, paired interval -1.76 to +3.76 points, p=0.52254. This exploratory evidence does NOT supersede H172's entirely separate 1200 developmental deals, where H126 won 252, learned won 226 and far won 228. Neither altered opening is promoted.

Pointwise W <= F, where actual win W and omniscient physical possibility F are respectively measured outside and inside the offline auditor. Thus learned +24 actual wins = +5 extra physically possible openings +19 fewer feasible-but-unconverted; far +10 actual = -6 physically possible +16 fewer unconverted. This is an exact sample arithmetic identity, not a causal explanation.

## Newly observed subgroup

Seat zero's initial private feature is the H171 triple (H116 opening action category, own rank-1 count capped at 2, indicator of duplicated future rank). It is fixed and computed exclusively from the first seat's own hand and known H116 action. Its categories and matched actual wins:

| Own starting feature | n | H126 wins | H172 learned wins | H172 far wins | learned extra wins A/B |
| --- | ---: | ---: | ---: | ---: | ---: |
| high,0,0 | 43 | 9 | 11 | 11 | 0 / +2 |
| **high,0,1** | **110** | **20** | **33** | **30** | **+5 / +8** |
| low,0,0 | 187 | 33 | 43 | 36 | +10 / 0 |
| low,0,1 | 229 | 48 | 45 | 49 | -5 / +2 |
| target,1,0 | 218 | 34 | 35 | 37 | -2 / +3 |
| target,1,1 | 149 | 41 | 39 | 31 | -5 / +3 |
| target,2,0 | 52 | 8 | 11 | 10 | +2 / +1 |
| target,2,1 | 12 | 3 | 3 | 2 | -1 / +1 |

In the **high,0,1** subgroup, the first speaker holds NO rank-1 card, has a reference first action of rank 4 or above, and possesses a duplicated future rank. Among 110 deals, H126 won 20 and learned won 33, **20 paired rescues versus 7 regressions**. Nominal unadjusted paired +11.82 points, approximate 95% interval +2.83 to +20.81 points, two-sided p~0.01916. Both cohorts had the same direction (+5/+8). Learned's first actual card changed on 95/110 subgroup deals; far's changed on 96. This subgroup was discovered by inspecting eight categories and both alternate policies: its p-value is post-selection, not independent confirmation. Some no-change hands still differ because the public codebook and conditioning mechanism differ.

## Unorthodox ledger and experiment consequences

1. An overall inferior earlier strategy may be beneficial on a PRIVATE starting-hand subgroup, but this is a descriptive hypothesis and the subgroup selection effect needs new validation.
2. It is INVALID to splice the H126 terminal posterior into H172 on one private class and H172's posterior elsewhere: a new conditional first-round strategy changes the public-history likelihood under every possible unseen original hand.
3. H176 therefore froze a genuinely new playable predeal conditional rule: only in high,0,1 select seat zero's highest singleton on turn one, leave the H116 opening unchanged in all other cases, and reconstruct the correct ORIGINAL labeled 30-card physical posterior for that entire new deterministic opening. See H176_SELECTIVE_SIX_PROTOCOL.md and h176_selective_six.py, with dedicated run https://github.com/udeudeude/solving-count-to-10/actions/runs/47667456367 . Its skeptical job passed and two independent 600-deal developmental actual-game cohorts were in progress at initial publication.
4. Reserve untouched new independent confirmatory seeds before making any champion claim. No H174 promotion: FOUR H154, FIVE H156, SIX H126, 11 historically independently confirmed gains.

Reproduce: python -m unittest -v test_standard_four_five_six test_h174_conditional_conversion_six test_h172_selfconsistent_six; python h174_conditional_conversion_six.py 977400000 500 --audit 5; python h174_conditional_conversion_six.py 978400000 500 --audit 5.
