# H468 exact original-dealer odds of H466's observationally identical worlds

**December 10, 2026. Mathematical original-shuffle result, not a playable strategy or newly measured success rate.**

H466 constructed two legally indistinguishable endgame worlds in each of FOUR, FIVE, SIX. Equal hypothetical world weights produce a conditional 1/2 minimax argument, but H466 carefully did **not** assert that the two rank-hand configurations have equal probability under a real original 30-card shuffle.

## Claim

In the *artificial hypothesis space consisting of exactly H466's two complete rank-hand configurations*, with every 30-card physical shuffle equally likely and the same deterministic public action chart, the original dealer induces these relative weights:

| STANDARD | YIELD-wins world's original-rank-multiplicity denominator | TARGET-wins denominator | Probability of YIELD world given **one of these two worlds** | Bayes-optimal choice **in this restricted pair** |
|---|---:|---:|---:|---|
| FOUR | 16 | 32 | 2/3 | YIELD obsolete 2 |
| FIVE | 16 | 8 | 1/3 | PLAY target 8 |
| SIX | 8 | 8 | 1/2 | Either |

The claim is exact. For a complete assigned rank-hand multiset with seat sizes L_s and multiplicity m_(s,r), the number of labelled deck permutations yielding that rank-hand allocation is

\[
\left(\prod_s L_s!\right)\left(\prod_{r=1}^{10}3!\right)
\Big/\prod_{s,r}m_{s,r}!.
\]

The total labelled shuffle count is 30!. Seat sizes and rank totals are identical across each pair of worlds, so their unnormalized prior weights differ only by the inverse product of private initial-hand duplicate factorials. H466's fixed early public action chart deterministically produces the identical prefix in both worlds, so restricting the prior to exactly these two complete worlds and observing that prefix does not change their likelihood ratio.

**Crucial restriction:** The actual conditional posterior includes many other physically possible deals, and the current qualified champions use DIFFERENT opening policies from H466's constructive chart. Therefore 2/3 and 1/3 are NOT actual champion action probabilities, NOT a proposed action rule, and NOT real random-game victory estimates. The result also does not undermine H466's worst-case 1/2 zero-error bound: minimax adversarial probabilities and Bayesian probabilities under a specified prior answer different questions.

## Skeptical verification

[h468_bayesian_world_odds.py](h468_bayesian_world_odds.py) independently derives the complete labelled-dealer probability by factorial enumeration; checks every rank occurs exactly three times, the original correct 8/8/7/7 or equal 6/5 seat sizes, identical public history and actor own hand, and independently replays all H466 action/world pairs. It then computes exact rational restricted-pair posterior weights. [test_h468_bayesian_world_odds.py](test_h468_bayesian_world_odds.py) also checks the general probability formula by exhaustively enumerating a separate miniature labelled-deck example.

This is a cross-disciplinary hypothesis check on the relation between **adversarial indistinguishability** and **Bayesian prior asymmetry**, not new champion progress. It motivates exact original-deal weighting in future early-stage private planned-action prediction, instead of treating observationally identical possibilities as equiprobable.
