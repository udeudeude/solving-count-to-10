# H334 completed: legal FOUR game correction changes benchmark and invalidates old holdout

**Original shuffled 30-card game results verified on source, 9 December 2026.** [Registered correction and audit](H334_SEVEN_ROUND_CORRECTION.md) · [all independent jobs PASS, 11 skeptical tests](https://github.com/udeudeude/solving-count-to-10/actions/runs/48328358444) · [literal two 600-game source records](H334_RAW_COHORTS.json).

The user-confirmed authentic FOUR game has initial hand sizes **8,8,7,7**, exactly **seven complete simultaneous four-player rounds maximum**, and ends with **two unused eighth cards**. Former `game.play` wrongly allowed an eighth round involving only the two long-hand players. That error also contaminated the FOUR terminal Bayesian payoff and the offline physical upper-bound oracle; all three implementations are now corrected, and [skeptical false-win and no-eighth tests](test_h334_corrected_four_rounds.py) passed independently.

| New independent 600-original-deal block | H220 corrected legal game | H262 corrected legal game | H262 rescues / regressions | Exact paired probability | Ghost eighth-round wins it would falsely add |
|---|---:|---:|---:|---:|---:|
| Start 2811400000 | 468/600 | **472/600** | 4/0 | 0.125 | 13 per strategy |
| Start 2812400000 | 464/600 | **465/600** | 1/0 | 1.0 | 24 per strategy |
| **Pooled** | **932/1,200 (77.67%)** | **937/1,200 (78.08%)** | **5/0** | **0.0625** | **37 per strategy** |

Every game was independently physically replayed with all four seats attributed on every played round, no eighth round, and precisely two abandoned cards on any completed seven-round loss. FIRST ghost witness seed **2811400007**; first H262 rescue seed **2811400074**. Paired point estimate H262 +0.417 percentage points, but pooled exact p=0.0625 does not qualify as evidence of a new champion. The previous claimed **H263 82.217%** was measured under an illegal variant and its FOUR champion designation remains **withdrawn**. Even adding hypothetical ghost wins cannot simply reconstruct a legal-winning percentage: the changed correct terminal optimization chooses potentially different final cards under the same public prefix.

This experiment validates the corrected game and exposes real extra-round false wins. It does not prove optimality for FOUR or change valid FIVE/SIX policies. As prospectively frozen, [H337](H337_FROZEN_LARGER_CORRECTED_FOUR.md) evaluates the small H262 advantage on two **new** 3,000-original-deal *development* blocks with a strict independent holdout qualification gate; it will not reuse the old illegal-rule H263 holdouts.

**Proof vs empirical evidence:** seven full rounds and two unplayed cards follow exactly from the stated rules and deal sizes; the false-win seed is an explicit physical counterexample; corrected winning frequencies are empirical samples, not population theorems. The post-six-round legal FOUR perfect-information ceiling is addressed separately in [H336](H336_FROZEN_CORRECTED_TERMINAL_HEADROOM.md).
