# H239 COMPLETE: dual-last-copy inversion is provably safe, yet no champion win gain

7 December 2026. [Theorem and frozen protocol](H239_DUAL_MONOPOLY_THEOREM_AND_FROZEN_PROTOCOL.md) | [all seven GitHub jobs passed](https://github.com/udeudeude/solving-count-to-10/actions/runs/47910765413) | [implementation](h239_certified_dual_monopoly.py) | [skeptical tests](test_h239_certified_dual_monopoly.py) | [independent physical-cut auditor](h239_independent_dual_cut_audit.py).

H239 augments H238: at the last two turns, if an actor privately holds the publicly certified last copy of current target t and the last copy of future u>t, but the champion would discard u now, swapping to play t now and keep u for the forced last turn is **pointwise non-regressing**. Baseline cannot win with the original choice, because t cannot be counted now and u would be exhausted; new choice can sometimes win. For obsolete alternative u<t, use H238's already-proved safe swap. Exactly one actor can hold the final target, so the two certificates cannot conflict. No champion opening or original posterior was altered.

## Actual original-game paired trial (prospectively frozen)

| Count | Independently paired original deals | Champion actual wins | H238 actual wins | H239 combined actual wins | H238 obsolete changes | Incremental H239 high-card changes | Real additional wins |
|---|---:|---:|---:|---:|---:|---:|---:|
| FOUR | 700 (350+350) | **559** (283+276) | 559 | 559 | 36 | 0 | **0** |
| FIVE | 700 (350+350) | **327** (165+162) | 327 | 327 | 48 | 2 | **0** |
| SIX | 500 (250+250) | **133** (80+53) | 133 | 133 | 2 | 0 | **0** |
| **Total** | **1,900** | **1,019** | **1,019** | **1,019** | **86** | **2** | **0** |

All games use original 30-card physical random deals, all active seats make one simultaneous public attributed move, H239 only sees own hand plus the attributed public trace, and all changed trajectories are independently replayed. ZERO real regressions as mathematically guaranteed; ZERO real rescues; exact two-sided paired p=1.0 per count. Incremental high-card certificate triggered only on FIVE seeds **1711500238** and **1712500101** (one per independent cohort). Neither rescued a true victory. No holdout promotion.

A separate, source-independent physical-cut audit exhaustively evaluated **458,949 counterfactual other-seat choice cases** across 36,000 independently shuffled physical 30-card partitions, finding **36,391 strictly rescuing synthetic cut-choice cases and no regressions**. Those are not champion victories; the cut target was selected, possibly unreachable from the full deal, and observations are correlated. The theorem is sound; this is an implementation check, not win-rate efficacy.

We then removed the cut-reachability concern by constructing **a valid fully playable original 30-card game for EACH count** in which H239's dual-last-copy intervention turns a defeat into a win. All [three exact reachable original-game witnesses](H239_REACHABLE_ORIGINAL_WITNESSES.md) were independently replayed and [verified in a passing Action](https://github.com/udeudeude/solving-count-to-10/actions/runs/47911426814). Critically, these use a fixed legal privately executable **scripted nonchampion** reference, not H220/H216/H196. Thus strict rescue is physically and privately feasible *in principle* without evidence of improved champion success.

**Research judgment:** conditional safety does not imply performance. Combined H239 has strictly more potentially useful actions than H238, but against incumbents such actions nearly never matter. Next substantive work should target earlier information-bearing actions and robust social protocols, not keep engineering tiny last-round substitutions. Historical count-specific champions unchanged. No THREE computation.
