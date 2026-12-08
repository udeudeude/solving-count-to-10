# H301 frozen actual-game test of H300 minimax public randomness

**Registered 8 December 2026 before any H301 complete-game observations.**
Original 4/5/6 STANDARD only, one card per active player, FOUR 8/8/7/7 unequal initial hands, three copies of ranks 1..10, no postdeal conversation or hidden-hand oracle. Do not use 3-player two-card games.

## Primary falsifier: H300's sharp worst-deal opening fairness may hurt complete-game victories

Predeal PUBLIC uniform lottery chooses k=1 singleton claimant FOUR/FIVE, k=2 SIX. Any own-hand double or triple rank-one holder claims. H300 provably optimizes worst-deal probability of counting rank 1 immediately, but SIX collision mass is 1000/4060 instead of H299's deterministic mean-optimal 250/4060. We need to measure downstream rank loss and complete-game victories, not just reopening another local score.

Two changed-opening arms share **exactly the same** subsequent no-posterior legal continuation:
1. **fixed**: original H299 `singleton claimant seat0 / all double-or-triple holders claim` opening;
2. **lottery**: original H300 public k-seat randomized appointment, all double-or-triple holders claim.

Both then use identical, fully specified public rotating target claimants and private monopoly / public last-copy certificates, using ONLY own-hand contents and public attributable action history, with obsolete-card and duplicate-discard fallbacks. Neither arm borrows H262, H216 or H196's **incompatible original-opening Bayesian posterior**. The frozen champions are present only as separate full-strength genuine-game benchmarks, **not** as matched continuation controls. No hidden opponents' unplayed cards are visible to live policies. No human communication after dealing.

The lottery role set is selected using a **separate predeal seeded pseudorandom stream** `Random(seed + 3300300000)`, without reading cards, and independently of the simulator's `Random(seed)` deal generator. In a mathematical uniform lottery the seed is an external public agreed random draw; deterministic pseudorandom streams are a reproducible approximation to that independence. The roles are known to all before cards are dealt.

## Preregistered source-deal paired cohorts

| Players | Original seed block A | Original seed block B | Deals per block |
|---|---:|---:|---:|
| FOUR | 2301300400 | 2302300400 | 500 |
| FIVE | 2301300500 | 2302300500 | 500 |
| SIX | 2301300600 | 2302300600 | 500 |

For every deal, compare full-game win/loss, rank-one unique/collision first-round results, full-trace divergence, paired rescue/regression discordances and exact two-sided binomial probability. Independently replay every complete trace through the original rules and check each turn's active seat list, including FOUR's eighth round. Record at least one rescue and regression seed whenever observed. Report separately for each count and both block signs, and pool only exact predefined blocks.

**Predeclared gate:** If BOTH separate blocks show higher actual victories for lottery than fixed, AND pooled exact paired p < 0.01, then study further with a *coherent stronger Bayesian continuation* on new original 4/5/6 paired cohorts. This same-tail comparison alone **never promotes** a champion. The stronger necessary champion gate is both positive preregistered development blocks and exact p < 0.01 against current champion on fresh original deals, then independent untouched 3000+3000 confirmations. Do not promote from this low-grade continuation, and do not spend virgin holdout seeds. Numerical rank-one improvements are not substitutes for victories.

**Source and skepticism:** [H301 module](h301_minimax_fullgame_trial.py), [independent own-hand/one-card physical tests](test_h301_minimax_fullgame_trial.py), [original-game six-cohort workflow](.github/workflows/h301-minimax-fullgame.yml).

No H301 results existed when this protocol was committed. In particular, no champion win improvement or superiority of minimax over fixed is claimed.
