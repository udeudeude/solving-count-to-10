# H327: A zero-target round is a perfect negative public group test

**Pointwise, all STANDARD 4/5/6 variants, no Bayesian assumption.** Building on [H325](H325_PRIVATE_PAIR_CERTIFICATE_THEOREM.md) and [H326](H326_FORCED_PLAY_SAFE_MONOPOLY_THEOREM.md), consider a still-needed target rank with exactly ONE publicly spent copy (two physical copies remain). Publicly elect one owner. That owner plays target whenever held; any other player possessing BOTH copies plays target by private numerical monopoly certificate; singleton nonowners play an alternative own card. Every active player must have at least TWO cards, ensuring the alternative exists. All moves are simultaneous and attributable.

**New information theorem:** If the public round contains ZERO target plays, the nominated owner certainly held no target, and the TWO surviving target copies occupy TWO DISTINCT nonowner seats. Proof: a holding owner would play; a nonowner with two would play; singleton nonowners can physically abstain. No target copy was played in the round, so the two holders and both copies remain after the public observation. The result holds for EVERY valid hidden deal, without opponent-hand information, after-deal speech, or probabilistic assumptions.

This observation can drive a public-history-dependent *elimination search*: never reappoint a publicly disproven owner while the same two copies remain unplayed. Each new distinct owner tests whether they possess one of the two copies. Conditional on all seats remaining active with at least two cards and the same charter continuing, a target claim must occur within the next `players-2` distinct nominations (at most `players-3` can fail) after the first zero claim: two distinct holders cannot fit in the final remaining single candidate seat. This is a conditional *eventual target play* guarantee, not an entire-game victory guarantee. The physical deadline may arrive before the search finishes.

## Exact finite uniform-slot null, not the real conditioned posterior

For one-rank survivors uniformly occupying two of the remaining physical slots, a no-target observation on nominated owner `o` leaves only distinct pairs of seats excluding `o`. If remaining hand sizes are `s_i`, the number of compatible placements is `D = sum_{i<j, i,j != o} s_i s_j`. A subsequent new nominee `j` holds target in exactly `N_j = s_j sum_{k != o,j} s_k` such placements. This is independently checked against direct enumeration of EVERY physical residual slot pair in [executable proof](h327_no_claim_elimination.py).

| STANDARD seats after first round | Public owner | Zero-target compatible placements | Next owner | Target success under uniform-slot null |
| --- | --- | ---: | --- | ---: |
| FOUR (7,7,6,6) | 0 | 120 | 1 | **84/120 = 70.0%** |
| FOUR (7,7,6,6) | 0 | 120 | 2 | **78/120 = 65.0%** |
| FIVE (5 each) | 0 | 150 | 1 | **75/150 = 50.0%** |
| SIX (4 each) | 0 | 160 | 1 | **64/160 = 40.0%** |
| SIX (3 each), after two rounds | 0 | 90 | 1 | **36/90 = 40.0%** |

All **124** combinations of player count, post-round-one/two hand-size geometry, first owner and next distinct owner are verified with two independent integer methods, plus chains of successive excluded nominees. These are static-slot null conditional rates; real attributable non-target plays change the **policy-conditioned original-deck posterior**, so the quoted percentages must NOT be treated as actual H326 posterior probabilities or champion victories.

## Surprising cross-disciplinary hypothesis and falsifier

This is an **adaptive group-testing** interpretation of a game round that apparently accomplished nothing: silence about a rank is a reliable public certificate that excludes one possible owner and proves distributed rather than concentrated ownership. A deliberate stall might improve future coordination, but also burns a round and an entire row of cards. The next falsifier is to measure the actual information value and *complete-game win rate* of adaptive elimination relative to H326's fixed rotating owner, reconstructing its own original physical-deal likelihood before any claim of success. No known strategy has been promoted by this theorem. No THREE research or untouched championship holdouts were used.
