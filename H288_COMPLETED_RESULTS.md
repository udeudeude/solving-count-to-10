# H288 completed original FOUR paired comparison: zero benefit and zero policy changes

**2026-12-08.** [Frozen protocol](H288_FROZEN_COALITION_FOUR.md) · [source](h288_coalition_four.py) · [four skeptical tests](test_h288_coalition_four.py) · [all three independent original-game jobs PASS](https://github.com/udeudeude/solving-count-to-10/actions/runs/48141252026).

The challenger uses H262's unchanged first six rounds and exact original-30-card initial-deal likelihood, then tries paired cooperative two-seat private type response flips, with H262 coordinate-polish and strictly better weighted score as a mandatory acceptance gate. Complete original `game.play(...,cards_per_turn=1)` traces replayed independently for both arms on all 1,200 matched original deals with unequal FOUR hands 8/8/7/7.

| Frozen start seed | Original deals | H262 victories | H288 victories | Rescues / regressions | Changed traces | Eligible terminal prefixes | Strict score improvements |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2034888100 | 600 | 500 | 500 | 0 / 0 | 0 | 338 | 0 |
| 2034988100 | 600 | 497 | 497 | 0 / 0 | 0 | 329 | 0 |
| **Pooled** | **1200** | **997** | **997** | **0 / 0** | **0** | **667** | **0** |

Exact paired two-sided probability = 1.0 with no discordant cases. Independent skeptical four-test job PASS; an additional 48 examined eligible prefixes from 80 tests supplied zero accepted joint search improvements.

This is a definitive null for the FROZEN candidate on these seeds, NOT a theorem that all globally jointly optimized tables coincide with H262. There are no rescue or regression seeds precisely because the entire action trace is unchanged. No virgin holdout and NO promotion. Preserve negative evidence: simple paired local escape plus individual coordinate descent does not find beneficial deviations from H262 in 667 real public prefixes, and always returns the incumbent's exact actions.

No THREE computations. FIVE and SIX live champions H216/H196 unchanged.
