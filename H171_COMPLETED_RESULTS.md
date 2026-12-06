# H171 completed: private first-round learning across FOUR/FIVE/SIX STANDARD

2026-12-06; all **seven** H171 source-skeptic and six independent evaluation jobs PASSED: https://github.com/udeudeude/solving-count-to-10/actions/runs/47660892628

## Frozen dataset and endpoint
Each count had 600 separate, physically shuffled training deals. Without exposing a held-out opponent's hand to the acting scout, a frozen low-dimensional private-hand codebook altered only seat 0's first action. Two NEW disjoint n1,000 original-physical cohorts per count then assessed exact omniscient last-two-round **opening feasibility**. The oracle is OFFLINE; these results are NOT actual wins. All original-engine full-trace replay, correct FOUR unequal 8/8/7/7 and public attributable one-card moves passed. Entire experiment has ZERO three-player two-card optimization.

| Count | Champion feasible | Learned aggressive feasible | Learned delta | Always far-spare feasible | Always high feasible |
|---|---:|---:|---:|---:|---:|
| FOUR, 2,000 | 1,550 (77.50%) | 1,550 (77.50%) | 0.00 points | 1,262 (63.10%) | 1,168 (58.40%) |
| FIVE, 2,000 | 1,213 (60.65%) | 1,209 (60.45%) | -0.20 points | 1,068 (53.40%) | 955 (47.75%) |
| SIX, 2,000 | 793 (39.65%) | 827 (41.35%) | **+1.70 points** | 817 (40.85%) | 816 (40.80%) |

FOUR trained no intervention whatsoever (all training feature groups' best net gain zero), despite 169/169 previously damaged FOUR openings being retrospectively one-action repairable in H170. FIVE learned +1 and -5 on the two blocks, pooled -4; the naive far-spare and high alternatives worsened physical opportunity by 7.25/12.9 points. SIX learned +2 and +32 feasible cases across the two blocks, pooled **177 rescues versus 143 regressions** (approximate paired 95% delta interval -0.05 to +3.45 percentage points; unadjusted exact discordant sign p≈0.0649). SIX far-spare +16/+8 = pooled +24, not a statistically conclusive improvement. SIX always-high -5/+28 = pooled +23, but wide discordance. The guarded learner selected no group for ANY count; equals the incumbent opening exactly. Baseline unconditional target rule also almost always reproduced incumbent (FOUR/FIVE exactly identical, SIX only 3 changes in second cohort).

Precommitted training table for SIX aggressive: ("high",0,1) -> high_singleton; ("low",0,0) -> high_future; ("target",1,0) -> high_future. Compare FIVE table in passing source job logs. Training samples 600/count and multiple candidate actions mean optimistic model selection; six evaluation blocks and multiple models must be taken into account. SIX +1.7-point physical-ceiling result is a *weak, promising diagnostic*, not a demonstrated victory improvement and not an independent champion promotion.

## Failure examples, mathematical distinctions, next decision
Source engine independently replayed altered prefixes. A SIX learner rescue appears at seed 973600005; a regression at 973600002. In cohort B SIX rescue at 974600006, regression at 974600035. FIVE learner regression 973500004 and rescue 973500023; FOUR far-spare regression 973400001 and rescue 973400025. These are physically feasible/infeasible witnesses, NOT necessarily actual game outcomes.

The counterintuitive central result is the first empirical gap between *near-universal clairvoyant local repairability* and a learned player-local test: a frozen seat-zero learner cannot discover any robust FOUR intervention with these hand features, and its confidence-gated candidate is identical to champion for all counts. A cautious SIX-only exploratory learner retains some opening opportunity. It does not solve the endgame. Follow up by making SIX's changed-opening posterior self-consistent and measuring full physical victories (H172). Do not use original H126 posterior on changed public histories.

[Source](h171_first_round_scout.py) · [Skeptics](test_h171_first_round_scout.py) · [Frozen design](H171_FIRST_ROUND_SCOUT_PROTOCOL.md) · [Passing jobs](https://github.com/udeudeude/solving-count-to-10/actions/runs/47660892628). No champion changes FOUR H154/FIVE H156/SIX H126, eleven previously independently confirmed historical improvements.
