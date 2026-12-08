# H259 COMPLETE: all 33 forced FOUR short+short ten collisions can be salvaged one turn earlier, offline

8 December 2026. [Source](h259_upstream_short_ten_swap.py) | [frozen audit charter](H259_FROZEN_UPSTREAM_SWAP_PROTOCOL.md) | [skeptical original-engine test](test_h259_upstream_short_ten_swap.py) | [verbatim two raw 1200-deal cohorts](H259_RAW_COHORTS.json) | [ALL THREE jobs PASS](https://github.com/udeudeude/solving-count-to-10/actions/runs/47994578567).

## New retrospective physical observation

In [H258](H258_INTERIM_RESULTS.md), **33/2400** original H220 FOUR games reached the penultimate round (index6) at public target10 with only two 10s surviving, one each compulsorily held by the short 7-card seats 2 and3. Both must play10, causing collision and defeat, and no decision ON that penultimate round can save the game.

At the immediately preceding round index5 those same short seats held TWO cards: their earlier intended play x and their compulsory future10. **What if one short player plays that 10 at index5 instead, and plays x at index6?** All other already observed player actions are frozen. Every adjusted action is physical, from the same original 30-card actual owner and publicly attributable, independently counted by the original engine.

| Original H220 seed cohort | Forced short+short losses | One-short-swap rescues at least one way | Seat2 alone succeeds | Seat3 alone succeeds |
|---|---:|---:|---:|---:|
| 1781400000..1199 | 11 | **11** | 10 | 10 |
| 1782400000..1199 | 22 | **22** | 19 | 22 |
| **Total** | **33** | **33** | **29** | **32** |

Of the 66 legal single-seat swaps tested, **61** converted a defeat into a complete game victory under frozen other actions; 28 games were rescued by either chosen seat, four by seat3 only, one by seat2 only. The key finite-cohort transition is 0/33 penultimate-possible rescues vs **33/33 one-round-earlier possible rescues**, not 33 new real policy wins. Original physical witness seeds: **1781400031** and **1782400043**. Three independent jobs (skeptic + two full 1200-deal cohorts) passed.

## Epistemic caveat: this is NOT a 100% actual-game winning strategy

The selection of WHICH seat to swap was diagnosed **after the original game**, using its complete physical hands; all other players' later actions were counterfactually HELD FIXED even though a genuine changed history would affect their Bayesian decisions. The team does NOT know the other players' hands when playing. These are retrospective physical possibility claims, not a 33/33 accessible win rate and not a theorem about all 30-card deals.

**New feasible strategy test:** [H260](H260_FROZEN_SHORT_TEN_PROTOCOL.md) implements a privately executable *pre-agreed seat3 early ten* in restricted observable situations and, crucially, **reconstructs the complete original-deck 4-seat posterior under the changed opening** before the last two adaptive plays. Its new actual-win experiments have independent fresh frozen deal seeds; do not pretend H259's reused source deals are its confirmation.

## Why this changes research direction

H256 and H257 target-only endgame repairs are limited by the incumbent's already near-optimal actual choices. H259 isolates a different failure: two people holding an indispensable rank could have scheduled one copy **earlier**, before their one-card compulsory collision. This suggests *round-aware scheduling and negative temporal correlation*, not another static endgame random election. The [H233 third-last-round headroom atlas](H233_COMPLETED_RESULTS.md) independently found 39/500 FOUR, 107/500 FIVE, 56/240 SIX extra physical wins by moving one decision earlier, but these also remain retrospective ceilings until converted into correct private-information strategies.

Confirmed true actual-win champions unchanged: FOUR H220, FIVE H216, SIX H196. No three-player work.
