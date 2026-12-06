# H194: SIX original-physical five-start public Bayesian portfolio

**Frozen before outcomes.** Six-player STANDARD, one card per active player, 30 cards with three copies each. **This experiment measures actual complete original-game decentralized team victories**, not physical feasibility or rank-one first-round singleton success.

## Why this might matter

H126 already reconstructs the exact original physical-deal posterior conditional on the first THREE publicly attributed rounds. At the fourth round, each player owns TWO cards; H126 coordinates contingent player-specific choice tables using single-seed coordinate ascent. H165/H168's observed traps show unilateral greed can fail even when there is a jointly superior contingent solution. H194 pursues a different escape: **nonlocal, radically different initial public codebooks** for the same posterior, retaining whichever has highest exact common-team victory expectation.

The engine's existing tested `exact_public_team_plan_six(..., starts="portfolio")` tries FIVE deterministic public starting tables: H116 baseline, minimum, maximum, complementary, and cyclic. Each receives two forward coordinate-ascent passes. H194 uses **`cap=10000, passes=2, order="forward", reference_id="h116", weighting="initial", starts="portfolio"`**, with no tuning after outcomes. Public prior is the original 30-card deal, not residual-card approximation. The first three rounds are **identical to champion H126** and no action depends on an opponent's actual hidden cards. Under the complexity cap, the portfolio's exact conditional expected-win score is **provably at least H126's**: the H126 single-start search is included as its first candidate; more starts never subtract a candidate. This does NOT imply any particular paired sample wins more games.

## Frozen experimental plan

Original `game.deal(6, Random(seed))`, `game.play(..., cards_per_turn=1)`, and independent physical replay. Two genuinely fresh nonoverlapping **400-deal** developmental cohorts, seeds **1030600000** (A) and **1031600000** (B), with the SAME physical deal in H126 and H194. Six source-engine positions are used for skeptical examples and all eligible public-prefix objective scores are nondecreasing against the H126 single-start baseline. Report wins, paired rescued/regressed deals, per-block signs, exact binomial paired p and public-position score improvements. Preserve positive and negative example seed witnesses. If the two blocks or pooled statistical signal are weak, do NOT promote. Only if materially promising, freeze new untouched ≥2x4000 matched actual-game holdouts with a multiple-comparison-adjusted criterion.

The optimization may actually lose on specific deals: conditional expectation integrates unseen hands, not clairvoyant opponent cards. Cost increase is about five times the endgame optimizer when posterior support fits the 10,000-rank-world cap. No post-deal discussion or hand reveal. Equal SIX hand sizes are fixed; FOUR/FIVE remain primary variants with independently confirmed H189/H188 protocols. **No THREE computation.**

## Unorthodox hypotheses

- **H194-A (open):** a totally wrong-looking contingency table (maximum, complement, cyclic), optimized under the correct posterior, can outperform refined H126 single-start ascent by reaching a distant coordination basin.
- **H194-B (risk):** exact conditional optimization gain may be almost zero because game-world constraints, not local optimization, limit successful conversion.
- **H194-C (future):** expand to coordinated seat-pair block ascent only if multiple public terminal positions show meaningful, repeatedly realizable expected gains, rather than optimizing an inconsequential first-round metric.

## Historical identity correction, 2026-12-06

The **H194 tested five-start policy is algorithmically identical to the previously published H133 multistart SIX policy** ([H133 original 360-deal results](H133_COMPLETED_RESULTS.md)), not a newly invented portfolio algorithm. In the eligible fourth-round histories it invokes precisely the same `exact_public_team_plan_six(...,10000,2,"forward","h116","initial","portfolio")`; its other-round and overflow fallbacks are likewise equivalent to H133 because H126 falls back to H116 outside eligible positions. H194's contribution, if its jobs complete, is a **new independent 2 x 400 original-game replication** on untouched seeds and rechecking the H133 implementation against current promoted repository champions. It must not be described as algorithmic novelty, and should not be promoted merely because developmental cohorts favor it. The exact mathematical noninferiority theorem itself was previously proved in H133. This correction was recorded before the H194 cohort results became available.
