# Solving Count to 10

Research into cooperative strategies for a 30-card game (three copies of 1 through 10).

## Established rules

Players receive all cards, face down to others. After dealing, no discussion of tactics, strategy or play and no revealing hands. Between games, unrestricted strategy discussion is encouraged. Each active player simultaneously plays a card (in the standard variant). All played cards are publicly attributed to their owners. If a value appears more than once in the same reveal, every played copy of that value is discarded and cannot count. Unique values count only in an unbroken sequence beginning at the next needed number. Other played cards are discarded. Count persists across rounds. Reach 10 to win; otherwise lose when success is impossible. Players with empty hands stop playing; unequal hands are allowed.

Variants: three players play two different numbers per round. Two-player play with three cards per player per round has been tried; whether same-player duplicate values are permitted remains undecided.

## Current implementation

`game.py` models the **standard one-card-per-active-player** game, not the three-player two-card variant. Each strategy receives only its own hand, the current target, and the public record of previous plays. No strategy sees other players' unplayed hands. It does not yet terminate early when a loss becomes logically certain; it continues until the cards run out, which does not affect win/loss.

Run: `python -m unittest -v` and `python game.py` (Python standard library only).

## Baseline experiment

10,000 deals per player count, seed 20261202, identical deals across strategies. Win rates:

| Players | Random | Lowest card | Lowest useful card | Highest card |
|---|---:|---:|---:|---:|
| 3 | 0.91% | 22.20% | 21.12% | 0.00% |
| 4 | 1.17% | 18.87% | 8.18% | 0.00% |
| 5 | 1.50% | 2.89% | 2.91% | 0.00% |
| 6 | 1.59% | 0.97% | 0.99% | 0.00% |

These are preliminary results, not optimality claims. Three-player results here are **not** for the official two-card-per-turn variant.

## Next investigations

Implement the three-player two-card rule, explore shared pre-deal conventions and deterministic player-specific policies, then compare on paired deals with confidence intervals. Solve reduced-deck games exactly to bound achievable performance.
