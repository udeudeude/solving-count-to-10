# Solving Hunter's Count to 10

A reproducible investigation into how to solve the cooperative 30-card game (three copies of each number 1 through 10). The objective is a strong human-playable strategy, the optimal achievable win probability, and eventually a proof of what can or cannot be guaranteed.

## Rules and variants

All cards are dealt privately. After dealing, no game-play, strategy, or tactics discussion and no revealing hands. Discussion *between* hands is encouraged. Cards chosen in a round are revealed simultaneously and publicly attributable to their players. Duplicate values in the same reveal **all clash** and count for nothing. Unique revealed values count only in an unbroken consecutive run starting at the next required number. Every revealed card is removed. Progress persists; win upon counting 10. A hand may be shorter than the others; players with cards continue. There is no reason to continue after success is impossible.

- Standard mode: one card per active player, useful for 4–6 player investigations and legacy comparisons.
- **Established three-player variant:** each active player reveals **two cards with different numbers** per round.
- Modeling assumption (not yet explicitly ruled on): if a player has cards but only one **distinct number** left, they reveal one copy, rather than violating the different-number restriction. This occurs in approximately 30% of simulated games for the current champion, so the assumption matters.
- Experimental two-player variant: three cards per player per round; whether copies of the same number are allowed within one player's play is unresolved and **not implemented**.

Policies receive only their own hand, the current target, the publicly attributable record of **prior** rounds, their player identity, and a local random generator. They never see opponents' remaining cards.

## Current three-player champion: rotating numerical ownership

**Best measured policy:** `two_time_division_singleton`, 62.41% wins in 20,000 untouched paired deals, with a Wilson 95% interval of **61.74%–63.08%**. This is a tested heuristic, **not** a proof of optimality.

Players agree before dealing to use fixed labels **A=0, B=1, C=2**. Number the rounds **r=0, 1, 2, ...**. In round `r`, the designated owner of card value `v` is the player with number `(v - 1 + r) % 3`. The ownership passes to the next player every round, **even if counting advanced**.

Each player selects up to two distinct values in the following order (within each category, choose lowest first): (1) assigned numbers not yet counted; (2) assigned obsolete numbers; (3) unassigned obsolete numbers; (4) unassigned numbers not yet counted. Choosing an unassigned card is permitted, but deprioritized.

**Critical public-information exception:** if the current required number has appeared **exactly twice** in previous revealed plays, anyone holding its remaining copy must prioritize it, because a collision is now impossible. The exception does not require knowing who holds the card.

This is a distributed, prearranged strategy with no post-deal communication.

## Out-of-sample results (official three-player variant)

20,000 **paired** independently shuffled deals, seeds `21000000..21019999`. Each row receives precisely the same deals; differences are not independent-sample comparisons.

| Strategy | Wins | Win rate | Wilson 95% confidence interval |
|---|---:|---:|---:|
| Lowest two distinct | 2,322 | 11.610% | 11.173%–12.061% |
| Fixed number ownership | 4,316 | 21.580% | 21.015%–22.156% |
| Rotate ownership after stalls | 7,164 | 35.820% | 35.158%–36.487% |
| Rotate ownership every round | 11,476 | 57.380% | 56.693%–58.064% |
| Every-round rotation + singleton rescue | **12,482** | **62.410%** | **61.736%–63.079%** |

The champion beats lowest-two by **50.80 percentage points**, approximate paired 95% interval **49.98–51.62 points**. This is a large improvement, but even the champion loses more than one-third of deals.

**Skeptical second pass:** on another 20,000 deals, seeds `21600000..21619999`, a separate public-history replay verified all simulated outcomes. Lowest-two won 2,252, time rotation 11,388, singleton-enhanced rotation **12,465**. The singleton rule improved **1,146** deals that plain rotation lost, but also lost **69** that plain rotation won (net **+5.385 percentage points**, paired approximate 95% half-width **0.333 points**). The champion is not pointwise dominant.

Example losing deal: seed `21600000`. Example deal where lowest-two wins but the champion loses: seed `21600045`. Use `skeptical_checks.py` to reproduce.

## Other experiments

Initial exploratory official-variant baselines (20,000 deals, seed 20261202): lowest-two 11.41%, fixed modulo ownership 21.92%, picking the frontier and the largest number just **0.01%**. Preliminary training and smaller independent validation across rotating owner policies found time-based rotation unexpectedly much stronger than assigning owners only when the count stalls. The 20,000-deal independent benchmark above was reserved from search.

Historical **one-card-per-player** benchmarks from the initial research (10,000 deals, seed 20261202), **not valid as official three-player comparisons**:

| Players | Random | Lowest card | Lowest useful card | Highest card |
|---|---:|---:|---:|---:|
| 3 (nonofficial mode) | 0.91% | 22.20% | 21.12% | 0.00% |
| 4 | 1.17% | 18.87% | 8.18% | 0.00% |
| 5 | 1.50% | 2.89% | 2.91% | 0.00% |
| 6 | 1.59% | 0.97% | 0.99% | 0.00% |

## Reproduction

Python standard library only. In the repository root:

```sh
python -m unittest -v
python official_results.py
python skeptical_checks.py
python search_rotators.py
python experiments.py
python compare_challengers.py
python search_policies.py
python game.py
```

`game.py` retains the previous one-card mode by default; pass `cards_per_turn=2` for the official three-player variant. `RECURRING_RESEARCH.md` defines the experimental seven-day hourly-work protocol; `RESEARCH_LOG.md` records findings, skeptical tests, unorthodox hypotheses, and unresolved assumptions.

## Open questions

No optimality bound for the full three-player game has yet been proven. Exact reduced-game solutions, stronger coordination protocols, signaling via attributable public plays, adversarial deals, and the effect of the duplicate-only fallback remain priorities. The hourly research protocol itself also requires evidence-based evaluation; producing a promising result in its first session does not prove it caused that result.
