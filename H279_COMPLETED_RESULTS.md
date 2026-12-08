# H279 completed: every sampled champion defeat has a physically valid winning schedule

**December 8, 2026. Constructive feasibility result, NOT a new privately playable strategy and NOT a universal theorem.**

[Preregistered frozen protocol](H279_FROZEN_OMNISCIENT_FEASIBILITY.md) · [reproducible post-game oracle search](h279_omniscient_feasibility.py) · [six complete source cohorts, full physical hand and trace witnesses](H279_RAW_COHORTS.json) · [seven successful independent GitHub jobs](https://github.com/udeudeude/solving-count-to-10/actions/runs/48080733985).

## Genuine original-deck results, two independent blocks per count

| STANDARD one-card players | Original games | Champion victories | Champion defeats | Defeats with independently replayed complete-game winning schedule | Uncertified |
|---|---:|---:|---:|---:|---:|
| FOUR (H262) | 160 | 128 | 32 | **32/32** | 0 |
| FIVE (H216) | 160 | 72 | 88 | **88/88** | 0 |
| SIX (H196) | 160 | 36 | 124 | **124/124** | 0 |
| **Combined** | **480** | **236** | **244** | **244/244** | **0** |

For each original champion defeat, an independent offline full-information search found a per-seat ordering of every card that advances the target beyond 10 under the real simultaneous one-card game. Each success was re-executed with the original 30 cards through the unmodified game.py and checked through independent_replay. The four-player case naturally preserves 8/8/7/7 initial hands and two inactive short-hand seats in the final round. All cards remain with their originally dealt player; no swaps or postdeal communication are introduced *within the hypothetical execution*. The omniscient **scheduler that picked the orders**, however, sees all hands after the champion game: thus this is not a valid live, decentralized policy.

Seeds and separate outcomes:
- FOUR first block 1981400000: 67/80 champion wins, 13 defeats all constructively salvageable. Second 1982400000: 61 wins, 19/19 salvageable.
- FIVE first 1981500000: 35/80 wins, 45/45 salvageable; second 1982500000: 37 wins, 43/43 salvageable.
- SIX first 1981600000: 24/80 wins, 56/56 salvageable; second 1982600000: 12 wins, 68/68 salvageable.

The frozen heuristic attempted at most six restarts times 2400 within-hand swaps per defeated deal, with early exit on genuine full-game success. **All 244 requested searches succeeded, not merely the eventual best-of-several cherry-picked cases.** The independently runnable four-plus-four test suite passed (8 tests). The raw evidence preserves at least three complete physical win certificates per block (18 fully specified hand/order/public-trace examples), plus every block's result. Concrete examples: FOUR original H262 defeat seed1981400000; FIVE H216 defeat seed1981500000; SIX H196 defeat seed1981600002. Full witnesses are in the JSON, not invented moves.

## Research interpretation

This is a sharp distinction between **physical existence** and **decentralized achievability**. On these 480 original decks, even the 244 defeats were not caused by unavoidable cards or insurmountable simultaneous play rules. They were caused by not executing a jointly successful schedule. The observation is **compatible** with a universal winnability theorem for FOUR/FIVE/SIX, but 480 random deals cannot prove that theorem, nor quantify performance attainable without private hand-sharing.

This strongly devalues incremental 'one-round collision improvement' as the sole route to a solution. The hardest part is implementing enough coordinated knowledge from **only one's private hand plus public attributable history**, or finding predeal protocols that systematically do so. Future research: (1) test adversarially concentrated original card allocations, not just uniform shuffles; (2) search for a universal constructive schedule using exact integer programming or a combinatorial theorem; (3) learn what information about an omniscient witness can be conveyed legally before/through play, without revealing hands or speaking after dealing. FULL retrospective oracle optimization is not itself a solution to the no-discussion game.

**Champions unchanged FOUR H262, FIVE H216, SIX H196.** No three-player work. The H279 source seeds are diagnosis data, not untouched holdouts for any future live strategy trained on them.
