# H630 new paired public-nominee reversal identity, FOUR/FIVE/SIX one-card STANDARD

December 13, 2026. **Prior-art boundary:** H345 already proves the marginal restricted first-row rank-one optimum (3108/2836/2560 out of 4060), H347 already identifies its collision Pareto frontier, and H314/H348 already used one/two nominees in coherent six-player games. H630's contribution is the following more discriminating **exact same-physical-deal paired overlap theorem** explaining why equal mean rates hide substantial opposite causal effects. It does NOT claim a new local optimum or any full-game victory improvement.

[Standalone physical-slot and independent weighted occupancy verifier](h630_nominee_paired_reversal.py) · [independent skeptical tests](test_h630_nominee_paired_reversal.py) · [independent CI](.github/workflows/h630-nominee-paired-reversal.yml). Original sizes FOUR(8,8,7,7), FIVE six each, SIX five each; 30 labeled physical cards, precisely three rank-1 copies. In either preagreed, legally playable rule, any private rank1 double/triple holder sends one rank1, while singleton rank1 holders send one only from publicly nominated seat(s); every nonclaimant has a legal non1 filler.

## Exact general theorem

Start with singleton rank1 nominee seat0. ADD one further singleton nominee seat j, keeping every other rank1 decision fixed. **For EVERY physical original deal, the property "precisely one rank1 card is sent" FLIPS if and only if seat j privately holds exactly ONE rank1 card.** Proof: without that singleton, the two policies play identical rank1 claims. With j holding exactly one, only TWO rank1 cards remain elsewhere; under the original one-nominee policy the other rank1 claimants can number at most one (one double holder or the original single nominee). Adding j changes that total from 0 to1, or from1 to2, so it reverses the unique-rank1 event pointwise. No other hidden hand information enters either action.

Consequently the EXACT number of discordant original rank1 card placements is

    D_j = s_j * C(30 - s_j, 2),

out of C(30,3)=4060, where s_j is seat j's original number of card slots. Let spectator seats be all except 0,j. The number of unique-rank1 rescues provided by the second nominee is

    R_j = s_j * SUM_{a<b, a,b spectators} (s_a * s_b),

because both other ones must be SINGLETONS in distinct unappointed seats. The corresponding regressions are D_j - R_j. These formulas require only the original physical 30-card model and the two fixed claimant rules, with no statistical sampling. They hold independent of FULL-game future counting.

## Paired original-deck outcome on all 4060 placements

| STANDARD | Both nominee rules succeed | ONE-only success | TWO-only success | Both fail | ONE total | TWO total |
|---|---:|---:|---:|---:|---:|---:|
| FOUR (added seat1, 8 cards) | 1652 | **1456** | **392** | 560 | 3108 | 2044 |
| FIVE (added seat1, 6 cards) | 1828 | **1008** | **648** | 576 | 2836 | 2476 |
| SIX (added seat3, 5 cards) | 1810 | **750** | **750** | 750 | 2560 | 2560 |

The **SIX paradox:** both nominees' marginal first-rank success rate is exactly 2560/4060, but on **1500/4060 = 36.9458%** of actual physical deals, which nominee rule succeeds is exactly reversed. Specifically 750/4060 ONE-nominee-only and 750/4060 TWO-nominee-only. The 18.4729-point reduction in rank1 double collisions under one nominee merely substitutes more no-claim openings; it does not imply better overall counting or actual final game victories.

**Independent skepticism:** Python independently enumerates all 4060 physically distinct triple-card slot assignments AND all rank1 multiplicity vectors weighted by product of combinations over seat capacities. Both yield the identical full 2x2 table. The skeptical suite independently iterates each of 4060 slot subsets and asserts the pointwise if-and-only-if flip, runs physically authentic original game.deal samples, and checks the closed formulas. These experiments use no opponents' hidden cards in a playing policy.

## Consequence for the new H629 actual-game ablation

[H629 frozen end-to-end full-game SIX experiment](H629_FROZEN_SINGLE_NOMINEE_ABLATION.md) compares precisely the seat0-only version against the seat0+3 version while preserving the non1 filler and reconditioning public Bayesian continuation. H630 proves that **mean first-row rank1 success alone cannot distinguish their game-theoretic merit**, even though they disagree on nearly 37% of original shuffled deals at the first-rank event. Examine which rescued or regressed total games correspond to these 1500/4060 opposing cases and how the altered filler exhausts future ranks. FOUR/FIVE results also show exact reversals but nonzero net first-rank losses from adding a second nominee, so extending six-player election patterns to those counts without examination would be inappropriate. Champions FOUR H384/FIVE H398/SIX H196 unchanged, virgin holds/pilot unaffected, three-player two-card variant secondary.
