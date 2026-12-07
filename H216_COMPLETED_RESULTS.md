# H216 completed: FIVE terminal multistart is strongly promising, not yet confirmed
7 December 2026. [Precommitted before outcomes](H216_FIVE_TERMINAL_PORTFOLIO_PROTOCOL.md); [source](h216_five_portfolio.py); [skeptical tests](test_h216_five_portfolio.py); [all three GitHub experiment/source jobs PASS](https://github.com/udeudeude/solving-count-to-10/actions/runs/47771356081).

## Genuine FIVE STANDARD complete-game results
Two physically independent, preregistered 400-deal original 30-card cohorts, H188 and H216 on the SAME dealt hands, no alternate opening, all players simultaneously play one card/turn and no hidden-hand policy leak:

| Frozen cohort | H188 actual wins | H216 actual wins | H216 rescued / regressed | Exact paired p |
| --- | ---: | ---: | ---: | ---: |
| A seeds 1341500000..399 | 201 / 400 | **222 / 400** | 31 / 10 | 0.00145049 |
| B seeds 1342500000..399 | 208 / 400 | **223 / 400** | 32 / 17 | 0.04438416 |
| **Pooled** | **409 / 800 = 51.125%** | **445 / 800 = 55.625%** | **63 / 27** | **0.000187756** |

The +36 extra actual wins correspond to **+4.50 percentage points**; approximate matched normal 95% interval **+2.20 to +6.80 percentage points**. This is *real game wins*, not an opening upper bound. Both independently seeded cohort signs are favorable. The objective is mathematically weakly nondecreasing conditional on the same original-physical public prefix because the H188 incumbent codebook is always included in H216's exact posterior portfolio, but this does NOT guarantee finite-sample superiority.

Qualifying codebook revisions: A 124 strictly higher exact team scores, 92 realized histories changed, 117 fallback positions; B 128 strict, 98 changed, 114 fallback. Mean exact posterior expected conditional gain across ALL 400 games: **+3.01273pp** in A, **+2.47679pp** in B. Unlike FOUR H215, this translates into actual winning gains. Representative true physical win rescue seed **1341500003** and regression **1341500066**; B rescue **1342500007**, regression **1342500006**.

## Design safeguards and skeptical checks
The H216 code re-enumerates all feasible original 30-card initial allocations for the altered H186 opening using H188's exact original-deal combinatorial weights, and independently checks identical world counts, posterior mass and baseline expected score against H188. Public simultaneous team codebook uses six initializations (incumbent, low, high, inverted incumbent, both parity starts), reverse and forward imaginary player optimization order, four sweeps, strict-score flips, common 5000-world fallback. All five agents select from their OWN remaining pair using the same public history, never anyone else's hand. The first FOUR rounds exactly equal H188 on all 800 physical paired deals. The source engine and independent replay check FOUR 8/8/7/7, FIVE 6 each, SIX 5 each, attributed one-card turn; no THREE experiment.

## Promotion status
**H216 is still a developmental challenger, not yet FIVE champion.** This was a 800-game developmental evaluation even with p<0.001. [H218 prospective frozen 8000-game confirmation protocol](H218_FIVE_FROZEN_CONFIRMATION.md), [source runner](h218_five_confirmation.py) and [independent H218 workflow](.github/workflows/h218-five-confirmation.yml) are committed, using completely new two 4000-game cohorts (seed 1361500000 and 1362500000). Prospective gate: BOTH favorable and pooled exact paired p<0.01, all three jobs passing. No H218 victory results were known when preregistered. Until H218 verifies, FOUR H189 / FIVE H188 / SIX H196 remain champions, with 14 historical confirmed true-win promotions.

## Unorthodox hypotheses ledger
- H216-A **supported in developmental outcomes**: extreme alternate initial choices can escape local team coordination minima.
- H216-B **partially supported**: portfolio includes reversed hypothetical seat order but has not independently isolated the reverse start's contribution. Do not claim reversed order alone causes the gain.
- H216-C **falsified on developmental sample**: unlike FOUR H215, mathematical gains translate into actual gains, though finite holdout uncertainty persists.
- H216-D **observed**: 231 of 800 deals use unchanged 5000-world fallback; opening/card protection remains an independent bottleneck.

Next: evaluate H218 without inspecting or modifying the frozen H216 policy; simultaneously use H217's count-specific oracle headroom to decide whether opening or terminal work is worth pursuing.
