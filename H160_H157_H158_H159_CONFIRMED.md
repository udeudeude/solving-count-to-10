# H160: prospectively independent H157/H159 confirmations and H158 falsification (2026-12-06 UTC)

## Decision (not an exploratory selection)

Read the precommitted protocols [H157](H157_FROZEN_FOUR_HOLDOUT.md) and [H158/H159](H158_H159_FROZEN_HOLDOUTS.md) BEFORE evaluating these runs. Each independent cohort used ORIGINAL 30-card physical deals, one own-hand card per active seat, simultaneous publicly attributable plays, no private opponent hands in live policies. FOUR retains physical 8/8/7/7 unequal hands. The original engine and a separate trace replay verified every altered history, with independent skeptical jobs passing.

All three H157 jobs PASSED: [H157 run 47618464663](https://github.com/udeudeude/solving-count-to-10/actions/runs/47618464663). All five H158/H159 jobs PASSED: [H158/H159 run 47618517532](https://github.com/udeudeude/solving-count-to-10/actions/runs/47618517532). Complete repository suite on preregistration SHA also PASSED: [47618517520](https://github.com/udeudeude/solving-count-to-10/actions/runs/47618517520). New post-promotion tests require separate verification.

## Untouched paired outcomes

| Trial | Original incumbent | Frozen challenger | Original incumbent wins | Challenger wins | Rescues | Regressions | Delta in points | Paired two-sided p |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| H157 FOUR 943400000, 4,000 | H129 | H154 | 2940 | 2996 | 145 | 89 | +1.400 | 0.00030496 |
| H157 FOUR 944400000, 4,000 | H129 | H154 | 2917 | 3011 | 166 | 72 | +2.350 | 1.013e-9 |
| **H157 FOUR pooled, 8,000** | H129 | **H154** | **5857 (73.2125%)** | **6007 (75.0875%)** | **311** | **161** | **+1.875 ± 0.531 (95%)** | **4.6413e-12** |
| H159 FIVE 946500000, 2,000 | H141 | H156 | 897 | 959 | 155 | 93 | +3.100 | 9.9363e-5 |
| H159 FIVE 947500000, 2,000 | H141 | H156 | 890 | 958 | 160 | 92 | +3.400 | 2.18895e-5 |
| **H159 FIVE pooled, 4,000** | H141 | **H156** | **1787 (44.675%)** | **1917 (47.925%)** | **315** | **185** | **+3.250 ± 1.091 (95%)** | **6.5973e-9** |
| H158 SIX 946600000, 2,000 | H126 | H155 | 450 | 450 | 196 | 196 | 0.000 | 1.000 |
| H158 SIX 947600000, 2,000 | H126 | H155 | 454 | 423 | 183 | 214 | -1.550 | 0.13205 |
| **H158 SIX pooled, 4,000** | **H126** | H155 | **904 (22.600%)** | **873 (21.825%)** | **379** | **410** | **-0.775 ± 1.376 (95%)** | **0.28550** |

The pooled uncertainty is an approximate 95% normal halfwidth for the paired per-deal difference, not for each separate win rate. The p values use the exact conditional paired-binomial test among discordant games. Neither candidate guarantees pointwise improvement. The two positive variants satisfy the predeclared criterion: BOTH disjoint cohorts positive, pooled p<0.01, audited source and skeptic checks passed. FOUR H154 and FIVE H156 are promoted; SIX H155 is rejected and H126 remains champion. H155's attractive small development score (+12/280) failed its untouched replication.

## Counterexample and rescue witnesses

- FOUR H154 rescue/regression: original seeds 943400011 / 943400036, 944400001 / 944400112.
- FIVE H156 rescue/regression: original seeds 946500010 / 946500016, 947500001 / 947500032.
- SIX rejected H155 rescue/regression: 946600008 / 946600002, 947600002 / 947600003.

Each seed was reported by the prospectively defined original-engine runner and can be replayed. For legacy study reproducibility the former champions are immutable functions `pre_h154_four()` (H129) and `pre_h156_five()` (H141); historical H157/H159 programs explicitly use them, not the mutable champion registry.

## Mathematics versus observed games

H153's duplicate-backed reserve theorem ensures that a privately held second copy of a voluntarily sacrificed future-rank card survives that seat's current play; it does NOT guarantee a surviving GLOBAL last copy, a victory, or even a non-colliding target. H154/H156 condition exact late team planning on the **actual changed opening and original physical-deal distribution**, not an invented independent residual deal. Conditional-expectation improvement is a mathematical property on those evaluated public prefixes; the above win improvements are empirical. SIX's observed counterexample falsifies the hypothesis that this opening-collateral idea transfers automatically to larger groups.

## Unorthodox next hypothesis

SIX's severe failure despite improved H153 opening feasibility suggests possible *epistemic fragmentation*: early duplicate collateral changes the publicly compatible residual hand-support geometry and creates harder terminal information sets. Compare H126/H155 paired original-deal outcomes stratified by (a) publicly dead future-ranks, (b) exact offline two-round feasibility, (c) public-compatible world count/entropy, and (d) actual terminal coordination regret. Crucially, oracle data must remain OFFLINE in the evaluator; no data-conditioned live policy may read an opponent's hand. Then precommit a distinct conservative SIX policy whose early intervention is permitted only when it improves an **own-hand, public-history conditioned proxy for whole-game feasibility**, not collision count alone. Use new development seeds, freeze its chosen settings before untouched holdouts.

**Pilot tally:** eleven independently confirmed historical incremental promotions (nine previously, plus H154 and H156). Their improvements are not additive into a single combined success probability; variants and baselines differ.
