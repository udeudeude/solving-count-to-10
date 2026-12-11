# H513: exact private-multiplicity contention optimum for original STANDARD deals

December 11, 2026. New deliberately unorthodox hypothesis: the problem of getting EXACTLY ONE copy of the next required rank onto the table resembles **slotted ALOHA, contention control in a radio network**, more than ordinary card optimization. A seat can privately count its copies of rank t; no one sees opposing hands or speaks after the deal. For one synchronized attempted counting round, choose target rank with probability q_c depending on OWN copy multiplicity c=1,2,3, otherwise reveal a non-target filler. Initial FOUR/FIVE/SIX hand lengths guarantee such a filler exists even with three copies of one rank. Independent private random coins implement this pre-agreed rule.

**This is a theorem about INITIAL-DEAL one-round singleton success, NOT a proven playable full-game winning protocol.** The champion's actual conditioned posterior after earlier plays is not the initial-deal prior. Do not extrapolate to complete game wins or substitute this naive rule for H384/H398/H196 without fresh prospective paired testing.

## Exact original dealer counting

Exactly three copies of any fixed rank appear in three of the 30 physical shuffled card slots, with 4060 equally likely triples. Seats are assigned cyclically by index modulo the player count. Let A be three distinct owner seats, B be a 2+1 split, C be all three copies owned by one seat:

| Standard player count | A, 1+1+1 | B, 2+1 | C, 3 | all cases |
|---|---:|---:|---:|---:|
| FOUR | 1680 | 2198 | 182 | 4060 |
| FIVE | 2160 | 1800 | 100 | 4060 |
| SIX | 2500 | 1500 | 60 | 4060 |

These are physical-deal combinatorics, **not** champion-conditioned residual ownership rates. Let singleton owner play independently with probability x, two-copy owner with y and three-copy owner with z. The exact probability of counting the rank is:

P = [3 A x(1-x)^2 + B(x(1-y)+(1-x)y) + C z] / 4060.

This is exact, not a Monte Carlo estimate. Obviously z=1 is optimal. For x below 1/2, the B term grows with y, so y=1. For x above 1/2, its optimum is y=0. In the first interval the derivative is 3 A(1-x)(1-3x)-B, giving the exact stationary optimum x*=(2-sqrt(1+B/A))/3. The other interval's only possible extrema are the endpoints plus roots x=(2 +/- sqrt(1-B/A))/3 when B<=A. Comparing this finite complete candidate set establishes **the global optimum is x=x*, y=1, z=1 for all THREE original player counts**.

| Variant | Best probability x when owning one | Optimal unique-target probability | Uniform one-third attempt | Naive own-aware attempt |
|---|---:|---:|---:|---:|
| FOUR | 0.160227 | **63.9733%** | 43.9464% | 49.9425% |
| FIVE | 0.215331 | **58.4120%** | 44.1708% | 48.2759% |
| SIX | 0.245030 | **55.1705%** | 44.2802% | 47.3180% |

Uniform one-third has x=y=z=1/3. Naive own-aware has x=1/3,y=1/2,z=1. Full deterministic simultaneous "always play when held" counts only the C monopolies: FOUR4.4828%, FIVE2.4631%, SIX1.4778%. Thus **private duplication should INCREASE the willingness to transmit**, while a single-copy holder should often defer. Naive always-send collides too often, and thinning ALL owners equally discards valuable certainty from 2/3-copy holders.

The independently implemented exhaustive verifier enumerates all 4060 triples and then independently sums Bernoulli attempt outcomes for each distinct ownership seat; it checks the derived polynomial, optimum and adversarial alternative x/y pairs.

## Why this is potentially important, and what is not yet established

1. The probabilities above describe ONE rank's initial, isolated counting attempt given all participants have a safe non-target alternative. Future rank interference, preceding rank completion, scarcity of rounds and delayed disposal of filler cards may overwhelm this local gain.
2. Each seat's multiplicity is private, so the rule is implementable without communication, correlated randomness or revealing hands. Its only common parameter is player count.
3. The credible next prospective original-deck test is NOT replacement of the entire champion by this opening rule. Compare a limited early-target-only override and a public-risk-gated override against frozen champions on two NEW matched blocks/count with separately implemented physical replay. Any rescue must outweigh lost champion coordination. Do not spend independent championship holdouts until predeclared advancement gates pass.
4. Explore an adaptive congestion-control variant using PUBLIC surviving-copy count and OWN copies. Earlier public plays change owner occupancy and the correct optimum; blindly retaining these opening probabilities would be another stale-posterior error.
