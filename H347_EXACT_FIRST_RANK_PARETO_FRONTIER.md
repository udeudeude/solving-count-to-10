> **Independent source verification COMPLETE, 9 December 2026:** [H347 all-count physical and marginal-risk mathematical tests 12/12 PASSED](https://github.com/udeudeude/solving-count-to-10/actions/runs/48362951297); [literal three source frontier records](H347_SOURCE_VERIFIED_RESULTS.json). Every nondominated pair below was source-verified by exhaustive original physical allocation and the full restricted action-table search. Still no complete-game win claim.

# H347: exact FIRST-ROUND success-versus-collision Pareto frontier for FOUR/FIVE/SIX

**9 December 2026 mathematical theorem, not game-win research.** [Full 4^n-policy enumerator](h347_first_rank_collision_frontier.py) · [skeptical independent combinatorial checks](test_h347_first_rank_collision_frontier.py) · [H345 exact underlying 4060 placements](H345_FIRST_RANK_OCCUPANCY_THEOREM.md).

## Precise setting

The original 30-card deck contains three copies of rank 1. Before round one, each player independently decides whether to play rank 1 as a deterministic function only of their seat and whether they privately hold 1, 2 or 3 copies. Other cards may be used for legal fillers, since each hand contains at least 5 cards. Three-copy holders can always be instructed to play 1 without harming rank1 counting or increasing the number of simultaneous rank1 claimants. Thus restrict three-copy actions to always play 1 without changing the Pareto frontier.

For a fixed full seat prescription, two **competing** first-reveal metrics are measured exactly across all 4060 equiprobable original physical rank1 placements: count rank1 **exactly once** (maximize); play rank1 **twice or three times** (minimize). The latter consumes needed cards without advancing rank1; when three are spent at once it is unrecoverably fatal. The frontier below exhausts all 4^n=2^(2n) first-round seat-indexed singleton and double-holder authorization tables with all triple owners authorized, not a handful of hand-picked schemes.

## Exact FULL non-dominated frontier

Each ordered pair is **(number of physical placements with collision, number with rank1 counted)**, both divided by 4060 to obtain the corresponding probability. Each subsequent point increases immediate success at the cost of more collisions. All listed frontier policies avoid playing rank1 three times without counting it.

| FOUR (8/8/7/7) | FIVE (6 each) | SIX (5 each) |
|---|---|---|
| (0, 2646) | (0, 2116) | (0, 1810) |
| (168, 2793) | (90, 2296) | (50, 1960) |
| (224, 2814) | (180, 2476) | (100, 2110) |
| (336, 2940) | (270, 2656) | (150, 2260) |
| (392, 2961) | (360, 2836) | (200, 2410) |
| (539, 3073) | | (250, 2560) |
| (560, 3108) | | |

At zero-collision budget, the best is H344's collision-free predeal public nominee + full private monopoly. At maximum immediate success, H345's public one-singleton nominee + any private 2/3-copy majority reaches 3108/2836/2560, but incurs collisions 560/360/250 respectively.

**Unexpected FOUR asymmetry:** The exact frontier is not a simple linear interpolation. The 8/8/7/7 deal makes authorizing a short-seat double-holder yield +147 successful placements and +168 collided placements; authorizing the other long-seat double-holder yields +168 successes but +224 collisions. Some intermediate risk budgets select a short-seat nominee instead, hence the distinctive **(539, 3073)** penultimate point.

## Independent marginal-gain theorem for a single nominated singleton

Let seat j be the ONLY nominated singleton rank1 claimant. Initially authorize only j among double holders and every triple holder. Now additionally authorize any another seat i that privately has two rank1 copies. Its precise incremental effect over the 4060 placements is:

- New collisions: C(s_i,2) × s_j. This is exactly the allocation with a two-copy holder i and the nominated one-copy seat j, so both play 1.
- New counted-rank1 placements (net of the above collisions): C(s_i,2) × (30 - s_i - 2 s_j). These come from 2+1 allocations whose singleton sits in some third, non-nominated seat, offset by the lost unique claimant when the singleton sits at j.

These increments are additive across enabled double-holder seats because only THREE rank1 copies exist, so no two different seats can both be two-copy holders. For FIVE this means +180 successes and +90 collisions for each additional double-holder seat; for SIX +150 successes and +50 collisions. Exactly these increments generate their linear frontier ladders. FOUR varies by the size of i and the nominated seat j.

**Critical limitation:** These count-versus-collision points are NOT the distribution of final team victories. A policy with higher counted-rank1 chance may exhaust rank2-10, lose public information or leave only one rank1 survivor after a two-copy collision. The H342 rotation catastrophe is a concrete warning. H346 separately precommits an actual-original-first-row comparison of the extremes against champions. Future larger game tests should choose a sensible resource/risk budget and derive a fresh policy-conditioned original-deck posterior, rather than treating more immediate counting as a theorem about winning.

No three-player two-card computation, no opponent hidden hand access and no untouched game holdouts were consumed.
