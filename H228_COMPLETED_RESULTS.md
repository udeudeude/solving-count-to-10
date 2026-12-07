# H228 complete: asymmetric SIX posterior portfolios did not pass actual-win gate

7 December 2026. [Frozen before testing](H228_FROZEN_PARITY_SIX_PROTOCOL.md) | [Source](h228_parity_portfolio_six.py) | [GitHub run: 3/3 jobs passed](https://github.com/udeudeude/solving-count-to-10/actions/runs/47829510243).

## Verified independent original physical-deal comparisons

The unchanged H196 SIX champion and opt-in H228 both use the original 30-card three-copies-of-each-rank deck, one simultaneous card per active player, five initially per player, and exactly the same first three rounds. A deterministic public contingent table is indexed exclusively by each actual actor's own final pair; no actual other hands are accessed. Every completed play is independently replayed against the actual physical deal.

| Independent seed block | Paired deals | H196 actual wins | H228 actual wins | H228 rescues | H228 regressions | Exact paired two-sided p |
|---|---:|---:|---:|---:|---:|---:|
| 1591600000 | 400 | 76 | 80 | 10 | 6 | 0.4544982910 |
| 1592600000 | 400 | 78 | 80 | 11 | 9 | 0.8238029480 |
| **Pooled** | **800** | **154 (19.25%)** | **160 (20.00%)** | **21** | **15** | **0.4050322461** |

Paired exploratory advantage +0.75 percentage points is **statistically inconclusive** and FAILS the prospectively registered p<0.01 development gate, notwithstanding both positive block signs. **H228 is NOT a new champion.** An independent 2x3000 confirmation is not justified under the frozen rule.

In the first/second block the exact original-deal endgame was eligible in 113/130 prefixes, with a STRICTLY higher exact model objective in 51/79; 281/268 were skipped (cap or extinct) and 6/2 games won before planning. Full-game histories changed in 40/59 cases. Per-prefix exact expected objective gain summed to 70.016/97.526 percentage points across each 400 games, equivalent to roughly 0.175/0.244 percentage points of unconditional expectation in the two blocks. Exact model dominance does not imply pointwise game dominance, and optimizer effort alone is not a confirmed increase in physically distributed wins.

First known rescue seeds: 1591600050, 1592600032. First regression seeds: 1591600003, 1592600116. Exact optimizer gains: 1591600000, 1592600005. These are **examples**, not fresh holdouts.

## Independent verification

The GitHub workflow's skeptical job and both 400-game jobs completed successfully on 2026-12-07. Eight skeptical tests passed: original FOUR/FIVE/SIX one-card deck and unequal active hands, physical attributed play, compatibility and ownership of private contingent tables, preserved H196 public opening, unchanged old optimizer path, and exact conditional objective weak dominance. The paired empirical comparison is separately reproducible using `python -u h228_parity_portfolio_six.py 1591600000 400` and the same with `1592600000`.

## Decision

Keep FOUR **H220**, FIVE **H216**, SIX **H196** as current independently confirmed champions. This is another meaningful falsification: wider shared Bayesian endgame coordination can improve its exact objective while remaining empirically unconfirmed on real physical deals. Do not recycle the H228 development seeds for post-selection significance. Prioritize FOUR early resource survival, FIVE late multi-player coordination, SIX rank extinction and coherent opening/ending changes; keep THREE secondary.
