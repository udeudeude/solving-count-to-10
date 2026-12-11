# H484 completed original 4/5/6 balanced-ten coalition research

December 11, 2026. The [prospectively frozen charter](H484_FROZEN_BALANCED_TEN_COALITION.md) was committed before original source outcomes. [All seven original H484 jobs PASS](https://github.com/udeudeude/solving-count-to-10/actions/runs/48753650842), covering six independent fresh 300-deal blocks, 1,800 physical original 30-card deals and three matched strategies (5,400 complete simulated games), plus mathematical/one-card skeptical checks. Exact literal winner arrays for all six blocks are in [H485_CAPTURED_H484_ORIGINAL_RECORDS.json](H485_CAPTURED_H484_ORIGINAL_RECORDS.json). [H486 weighted exact mathematical tests PASS](https://github.com/udeudeude/solving-count-to-10/actions/runs/48754011397). A separately implemented [H485 second-source physical replay and archive/tamper audit](https://github.com/udeudeude/solving-count-to-10/actions/runs/48754207121) was launched, but is **not counted fully passed** until all seven jobs complete.

## Prospectively matched original full-game results

| Variant | CHAMPION | H484 PILOT | H484 BALANCED | BALANCED rescues / regressions vs champion | Exact paired two-sided p |
|---|---:|---:|---:|---:|---:|
| FOUR | **484/600** | 458/600 | 457/600 | 0 / 27 | 1.490116119e-8 |
| FIVE | **333/600** | 330/600 | 331/600 | 1 / 3 | .625 |
| SIX | **153/600** | 149/600 | 152/600 | 2 / 3 | 1.0 |

Block-level champion / BALANCED wins: FOUR 246/228 and 238/229; FIVE 164/163 and 169/168; SIX 74/73 and 79/79. **All prospective advancement requirements FAIL**: no variant shows improvement in both blocks and the required paired probability. Neither FOUR nor FIVE nor SIX received a new champion, no championship holdouts were consumed, and three-player optimization was not performed. Actual qualified champions remain H384, H398, H196.

The response target was actually ten at the relevant stage in just FOUR **90/600**, FIVE **34/600**, SIX **16/600** games; interventions are genuinely rare, especially in SIX. BALANCED produces two genuine SIX rescues (e.g. seed `20408860037`) but three champion regressions (e.g. seed `20408860041`). FOUR has zero rescues and 27 regressions (e.g. seed `20408840005`). In FIVE, seed `20408850111` is an actual PILOT-over-BALANCED case, demonstrating that the new balanced protocol does not pointwise dominate its predecessor. Its net FIVE benefit relative to PILOT is merely +1/600 and SIX +3/600, neither a qualified champion improvement.

## Two distinct mathematical conclusions, not game-winning rates

1. [H484 exhaustive rank-count theorem](H484_FROZEN_BALANCED_TEN_COALITION.md): at FIVE/SIX penultimate target ten with exactly two cards per seat, a fixed half-coalition is optimal under uniformly distributed subsets of two or three *distinct singleton-ten holders*. In unweighted ten-ownership classes, FIVE PILOT40 vs BALANCED45 of50, SIX PILOT57 vs BALANCED69 of77. These classes are NOT equally probable under the champion's actual public play history, and the two strategies are not pointwise ordered.
2. [H486 exact weighted slot theorem](H486_WEIGHTED_TEN_COALITION_THEOREM.md): under a more physical but still deliberately unconditioned exchangeable two-card slot distribution, balanced coalition is optimal among fixed subsets. At SIX with three surviving tens, PILOT wins 140/220 weighted ten-slot arrangements, BALANCED 204/220; at FIVE, 88/120 versus 112/120. The complete exhaustive independence tests passed. These fractions **are not shuffled-deck full-game win rates or actual champion-conditioned likelihoods**.

Both findings explain a central research failure mode: a mathematically optimal action chart under a symmetric residual-card model can underperform a champion whose previous public plays strongly select which hidden states remain possible. A coalition should be chosen, if at all, from legally conditioned public, seat-attributed rank history, not a fictitious exchangeable posterior.

**Verification constraints:** Original source compares identical qualified champion openings and only changes the FOUR last seventh or FIVE/SIX penultimate target-ten row. FIVE/SIX last rows use their one compulsory physically held card, never a stale champion posterior on altered opening. FOUR uses seven full rounds, leaves two unused long-hand cards, never fabricates an eighth round. Every simultaneous move is public and seat-attributed, with no discussion, private-hand leakage, or post-deal signals. H485 second-source verification status must be checked separately before asserting independent full pass.

The historical December 2–8 pilot evaluation is unchanged: mathematical theorem counts, experimental job counts, and the negative/noisy H484 comparisons do not qualify as improvement. Next genuinely new direction: infer actionable **seat-specific ten intention under a public-history-conditioned distribution** or intervene earlier than the terminal single rank. Avoid further unconditional static-coalition sweeps.
