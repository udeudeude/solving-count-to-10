# H138 complete: strong same-round preservation, but displaced progress

[**All seven skeptical/source and six independent development jobs passed**](https://github.com/udeudeude/solving-count-to-10/actions/runs/47602684670) on 2026-12-06 UTC. Original one-card engine, attributable simultaneous choices, FOUR's 8/8/7/7 unequal physical deal, and honest first-fatal replay were audited. 2,000 *fresh* physical deals per cohort; two cohorts per player count, total 12,000 original openings. Predeclared [exact scope and wild ledger](H138_SHADOW_COLLISION_PROTOCOL.md).

## Paired SAME-PREFIX, ONE-ROUND fatal-rank certificates

Each row changes a full single simultaneous slate, with each seat independently selecting from **only its own current hand and earlier public history**. The original champion's prior history is held fixed. We recompute current target and new public exhausted ranks. The original histories are reused separately at subsequent rounds: **do not read the shadow totals as the results of 4,000 coherently modified games or as victory rates**.

| STANDARD | Eligible original opening rounds | Baseline newly fatal rounds | Arm | Shadow newly fatal rounds | Averted / introduced individual fatal rounds | Changed seat decisions | Immediate target behind / ahead |
| --- | ---: | ---: | --- | ---: | ---: | ---: | ---: |
| FOUR | 20,525 | 951 | last | **581** | 444 / 74 | 2,837 | **2,187 / 9** |
| FOUR | 20,525 | 951 | role | 862 | 282 / 193 | 16,560 | 4,619 / 615 |
| FOUR | 20,525 | 951 | scarce | 817 | 280 / 146 | 7,082 | 3,380 / 226 |
| FOUR | 20,525 | 951 | fresh | **1,026** | 10 / 85 | 9,478 | 2,160 / 453 |
| FIVE | 13,880 | 2,026 | last | **1,166** | 982 / 122 | 3,382 | 1,747 / 170 |
| FIVE | 13,880 | 2,026 | role | 1,735 | 347 / 56 | 1,966 | 1,080 / 17 |
| FIVE | 13,880 | 2,026 | scarce | 1,735 | 347 / 56 | 1,836 | 1,026 / 14 |
| FIVE | 13,880 | 2,026 | fresh | 2,026 | 0 / 0 | 130 | 57 / 3 |
| SIX | 10,068 | 2,370 | last | **1,784** | 680 / 94 | 2,555 | 1,248 / 171 |
| SIX | 10,068 | 2,370 | role | 2,000 | 442 / 72 | 6,489 | 1,190 / 489 |
| SIX | 10,068 | 2,370 | scarce | 2,095 | 333 / 58 | 1,594 | 712 / 120 |
| SIX | 10,068 | 2,370 | fresh | 2,281 | 107 / 18 | 4,895 | 512 / 382 |

All rows are pooled from separately verified 2,000-deal cohorts. The two cohorts are also individually recoverable in [GitHub's original execution logs](https://github.com/udeudeude/solving-count-to-10/actions/runs/47602684670), with full first-rescue and first-regression witnesses.

## What is genuinely established

1. **Last-copy deferral immediately reduces newly fatal public rounds in every count.** On this original-prefix diagnostic it reduces FOUR 951→581, FIVE 2026→1166, SIX 2370→1784.
2. **The cost is unusually large and asymmetric.** FOUR moves the immediate public target *behind* the incumbent in 2,187 original-prefix rounds, but advances farther in only nine. FIVE falls behind 1,747 versus ahead 170; SIX 1,248 versus ahead 171. These differences may reflect deferring valuable target-adjacent cards. Repeated full games are required to determine the net effect.
3. **Protecting unused ranks indiscriminately is not automatically safe.** The `fresh` role policy actually raises FOUR's immediate rank-death count by 75, while accomplishing no net certificate reduction for FIVE despite 130 modified choices. Thus the intuition that all zero-public-copy ranks require strict rotating ownership is refuted as a universally useful local rule.
4. These are **same-prefix exact counterfactual observations**, not theorems about victory probabilities, and not independent championship confirmations. The earlier H137 omniscient repair rate was a physically legal *offline* one-person existence result; H138 supplies a legal individual decision rule but has only been assessed locally.

## Follow-through

Implemented [H139 coherent end-to-end full-game test](h139_coherent_collision_standard.py) and [source skeptic tests](test_h139_coherent_collision_standard.py), with 2×400 fresh original-deal development comparisons per count in [frozen workflow](.github/workflows/h139-full-collision-standard.yml). All H139 contenders use **the same policy-independent anonymous physical residual model for their last-two-round planning**. This is deliberately different from the original-history-conditioned posterior of the H129/H127/H126 champions, which would be invalid after a changed opening. Include `untouched` as a direct terminal-model ablation and still compare to the genuine champions. Never claim the anonymous model is the true selection-conditioned posterior.

**Research priority:** determine whether the local rank-preservation benefit survives coherent complete play despite slowed progress, first separately for FOUR/FIVE/SIX. If no arm improves real paired wins, stop promoting same-round diagnostic gains and design an exact consistent posterior for a new opening convention. No champion changes from H138.

**Champion status:** FOUR H129, FIVE H127, SIX H126. Eight independently verified incremental pilot improvements persist.
