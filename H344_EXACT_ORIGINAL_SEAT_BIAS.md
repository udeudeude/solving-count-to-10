# H344: unequal initial FOUR hands create an exact 5.17-point nomination advantage

**Original-deck mathematical result, 9 December 2026.** Reproducible [physical 4,060-combination enumerator](h344_original_seat_bias.py) independently checks the closed form in FOUR/FIVE/SIX. This is an exact before-any-reveal calculation, **not** H335's policy-conditioned first-public-card posterior and **not** a completed-game victory probability.

## Theorem

The physical deck has three copies of each rank 1..10, uniformly shuffled into 30 distinct positions. A prearranged public seat j may legally claim current required rank t when its own private hand contains it. To avoid collision, every other seat must abstain from t unless it privately owns **all three** copies (a monopoly certificate). At the beginning of the game every player has more than one card, so a non-nominee single- or double-holder can always discard another rank, making the described protocol legally executable.

If player j has `h_j` cards and seat i has `h_i`, then EXACT probability of at least one and at most one authorized target claimant is

`[C(30,3) - C(30-h_j,3) + Σ(i≠j) C(h_i,3)] / C(30,3)`.

**Proof.** A claim occurs either (a) the nominated seat has at least one of three target copies, or (b) the nominated seat has none, but another player has all three, allowing its private monopoly certificate. The disjoint probability for (a) is `1-C(30-h_j,3)/C(30,3)`. In (b), the three target positions all lie in the same non-nominated player's hand, and those per-player cases are mutually exclusive, totaling `Σ(i≠j) C(h_i,3)/C(30,3)`. At most one person can act on these conditions because any outside monopoly precludes target ownership by j or any other claimant. No unobserved information is consulted by a player. The result is exact.

## All primary STANDARD counts: full 30-card original deal

| Variant, physical hand capacities | Public nominated seat | Exact successes out of 4,060 possible rank-copy placements | Claim opportunity |
|---|---|---:|---:|
| FOUR 8/8/7/7 | One of the **8-card** seats | **2,646** | **65.1724%** |
| FOUR 8/8/7/7 | One of the **7-card** seats | **2,436** | **60.0000%** |
| FIVE 6/6/6/6/6 | Any seat | **2,116** | **52.1182%** |
| SIX 5/5/5/5/5/5 | Any seat | **1,810** | **44.5813%** |

The exact FOUR gap is `(2646-2436)/4060 = 210/4060 = 5.1724 percentage points`: a seat initially holding only **one extra card** makes a materially superior *unconditioned rank claimant*. This is stronger than the naive one-card/30 gain because the fixed seat is more likely to have *any of three copies*, with a monopoly exception. In FIVE/SIX the original capacities are equal and no such structural seat preference exists before public play. Their strong H335 later public-card inference gain must therefore come from **information in observable plays and policy-specific selection**, not an intrinsic unequal-seat deal advantage.

**Critical scope:** This EXACT predeal result MUST NOT be substituted for the **second-round conditional** H333/H335 public election after the first row has been revealed. The public history is informative about each player's remaining cards, original strategy may be asymmetric by seat, and card copies have already been played. Reusing the unconditional 65.17% as an observed second-round or full-game success rate would be incorrect. The old incorrect eighth FOUR round does not affect this purely first-round physical result.

## Reproducibility

The independent implementation enumerates each of the `C(30,3)=4060` distinct placements of a given target rank's physical copies and assigns placements to 8/8/7/7, 6/6/6/6/6, or 5/5/5/5/5/5 seat partitions. It separately checks every nominated seat and every one of the four/five/six independent closed forms. This is finite exhaustive verification, not a Monte Carlo estimate. No untouched strategy-development or confirmatory holdouts are involved.

**Research consequence:** FOUR should generally prefer a larger-hand nominee *prior to any other evidence*, but once public attributable plays exist that simple capacity advantage can be defeated by opponent-policy likelihood. A sensible future original-posterior charter could combine hand-size priors with publicly inferred candidate probabilities rather than treating seats symmetrically or treating the predeal bias as timeless.
