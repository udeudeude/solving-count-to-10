# H375 completed: rotating public terminal ownership improves weak play, but SIX resource preservation still fails to win

**2026-12-10. ALL SEVEN DEDICATED GITHUB SOURCE JOBS PASSED**: [fully replayed original source workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/48486557157) · [literal original six per-count 300-deal stdout records and independently decoded all 1,800 seed-level flags and paired probabilities](H375_VERIFIED_ORIGINAL_RECORDS.json) · [source](h375_terminal_ownership_standard.py) · [skeptical tests](test_h375_terminal_ownership_standard.py) · [precommitted charter BEFORE source outcomes](H375_FROZEN_TERMINAL_OWNERSHIP_STANDARD.md).

The experiment froze the same original H373 opening codebook for each player count in three variants: **reference**, **gentle resource reroute**, **near-budget rank protection**. It crossed each opening with three deliberately **non-Bayesian but completely legal** terminal instructions: `min` (weak control), `frontier` (smallest still-needed rank), and `owned` (public round-rotating rank-to-seat ownership, own two-copy current-target monopoly, public last-copy override, obsolete filler, spillover fallback). Each candidate uses ONLY its own remaining cards, prior public attributable plays, seat and current target. After dealing no discussion, hidden-hand query, hand reveal, or exchanged signals other than the legally attributable simultaneous plays. All source games were independently replayed. The omniscient last-two-row feasibility check is **postgame-only**, never used by a live player.

## Actual complete-game legal victories from 2 × 300 new paired original deals per count

| Opening / terminal | FOUR (600) | FIVE (600) | SIX (600) |
|---|---:|---:|---:|
| **Qualified champions H262 / H216 / H196** | **459** | **293** | **161** |
| Reference / min | 389 | 111 | 48 |
| Reference / frontier | 389 | 124 | 37 |
| Reference / public-owned | **402** | **186** | **84** |
| Resource-rerouted / min | 308 | 112 | 42 |
| Resource-rerouted / frontier | 367 | 124 | 39 |
| Resource-rerouted / public-owned | 347 | **187** | 68 |
| Near-budget protected / min | 157 | 60 | 29 |
| Near-budget protected / frontier | 131 | 58 | 19 |
| Near-budget protected / public-owned | 169 | 126 | 61 |

The new **public owner** terminal strategy genuinely improves a fixed **reference** opening over its identical-opening weak min-card ending in **all three** player counts:

- FOUR **389 → 402**, 13 paired rescues, zero regressions, exact two-sided p = **0.000244** (+2.17 percentage points).
- FIVE **111 → 186**, 101 paired rescues, 26 regressions, exact p = **1.24×10⁻¹¹** (+12.50 points).
- SIX **48 → 84**, 50 rescues, 14 regressions, exact p = **7.07×10⁻⁶** (+6.00 points).

This is a reproducible **playable distributed coordination improvement over a deliberately weak control**, not a newly qualified champion. Every candidate still performs worse than its existing Bayesian champion. Comparing the **best experimental arm** to the respective qualified champion, FOUR 402 versus459 (24 paired rescues,81 regressions, p=2.08×10⁻⁸ in the *wrong* direction), FIVE 187 versus293 (26/132, p=2.79×10⁻¹⁸ wrong direction), and SIX 84 versus161 (17/94, p=4.26×10⁻¹⁴ wrong direction). These are large new development samples, not virgin promotion holdouts, and the strict promotion gate fails at all counts.

## Primary six-player hypothesis: physical rescue still fails under a better terminal code

| Six-player opening | Perfect-information existence after three rounds / 600 | Actual wins with public-owned endgame / 600 |
|---|---:|---:|
| Reference | 253 | **84** |
| Gentle resource reroute | 281 | 68 |
| Aggressive near-budget protection | **286** | 61 |

Resource reroute **creates 61** physical rescue cases where the reference opening is impossible; the public-owned continuation actually wins **9** of those 61, while the weak min continuation wins **9** of those same 61. Aggressive near-budget creates **82** new feasible cases and the public-owned continuation wins **15** there, versus **8** with weak min on those identical 82 deals. However this additional conversion does not compensate for losses among positions already playable. For the SIX **owned** comparison, reroute versus reference has **16 wins rescued/32 wins regressed** (−2.67 points, exact paired p=.0293); near-budget has **19/42** (−3.83 points, p=.00444). Neither constitutes evidence for promotion, and both are far worse than H196. A selected conditional subset must not be treated as a randomized experiment or as proof of why those seats failed.

H375 creates additional physically winnable states but loses actual wins even with a substantially more capable terminal ownership code. This strengthens the earlier H373 finding beyond its particular weak min continuation, without proving that **all** information-aware continuations must fail. The correct original-deck posterior of a modified opening, or a stronger genuinely distributed exact terminal optimizer, remains untested here.

## Distinct count-specific lessons and falsification

FOUR's aggressive protection reduces physical feasibility **438 → 285** and near-owned actual victory **402 → 169**, both catastrophic; reference owned still trails H262. FIVE's near-budget increases physical feasibility **379 → 395** but collapses reference-owned real victories **186 → 126**. Gentle reroute is almost a no-op in FIVE (reference-owned 186, rerouted-owned187, exact one-game rescue, no clear benefit), which fits the earlier evidence that FIVE suffers often from **two same-rank cards** spent in the same round rather than SIX's single last-copy fatality mix.

**Unorthodox hypothesis tested, result:** a public cyclic rank-ownership code can improve actual coordination substantially even though it never learns other players' hands, but physical conservation plus ownership is NOT sufficient to rival an original-posterior-conditioned Bayesian policy. An allocated target seat may lack the needed rank, and unassigned owners' higher-rank filler can cause new obstructions. These are plausible mechanisms, not measured causality in H375.

**Limits and audit:** 30 original physical cards, exactly three of each rank, simultaneous attributable one card per active player per round; FOUR 8/8/7/7 with exactly **seven full rows**, two unplayed, FIVE six rows, SIX five. Two disjoint fresh original 300-deal development blocks per count, six jobs plus separate skeptical job ALL PASSED. Independent JavaScript reconstruction checked every original 300-result flag, each source paired result and p, all actual wins being contained in physical feasibility for their exact opening, full 600-deal pooled discordant pairs, and conditional conversion counts. Source engine also independently replayed all individual complete games. Broad old historical test suite may still contain invalid FOUR eighth-round assumptions, irrelevant to seven dedicated H375 passes.

**Next useful experiment:** abandon weaker all-round heuristic competition against Bayesian champions. For SIX, reconstruct each changed opening's **original-30-card conditioned posterior** and optimize its terminal action tables as a coordinated multi-seat posterior objective, separately for the gentler reroute, or try public signaling/ownership rules targeted at the first three rounds where 109/200 earlier H196 prefixes became irrecoverable. For FIVE, focus on **preventing two-seat same-number collisions** without destroying public coordination. For FOUR, do not impose broad last-copy risk budgets. No three-player optimization, no untouched championship holdout, no champion promotion. Keep dated Dec2–8 pilot assessment unchanged by Dec10 activity.
