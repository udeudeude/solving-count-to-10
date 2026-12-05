# Obsolete-card timing-channel capacity: an auditable upper bound

## Context and status

This is an **exact conditional theorem plus a reproducible observational test**, not a victory-rate claim or a new playable champion. FIVE/SIX conditional witness worlds in `INDISTINGUISHABLE_TERMINAL_BOUND.md` proved that a one-bit card-order message could resolve a local information obstruction. The open problem is whether usable message opportunities occur under competitive 4/5/6 STANDARD strategies often enough to matter.

We examine a conservative channel class: **reorder two different already-obsolete cards that one seat's existing policy would have played in two consecutive rounds**. The full baseline trace is used by the outside research auditor to *locate* eligible windows. That retrospective choice is not available to an actual player and must never be passed into a proposed real strategy. The source engine checks the exact frozen-action theorem and separately attempts a reactive counterfactual. A reactive posterior rejection is explicitly counted as a model incompatibility, rather than being hidden by a fallback.

## Theorem 1: immediate-count invariance

At round `r`, let the public target be `t` and let seat `p` be scheduled to play `a` at round `r` and `b` at `r+1`. Assume `a != b`, `a < t`, `b < t`, and that these are consecutive turns in which `p` remains active. Replacing the seat's first play `a` with `b` while everyone else makes their fixed round-`r` choices leaves the new target unchanged.

**Proof.** Neither `a` nor `b` can equal the current target `t` or any successor counted this round. The number of occurrences at every value `>= t` is therefore unchanged. The source game's target-advance function checks only a consecutive sequence of singleton counts beginning at `t`. Thus round-`r` advancement is invariant. Moreover `a` remains in the seat's hand at round `r+1`, so a local, legal return play exists. No opponent's private hand is required for either action. QED.

## Theorem 2: frozen-other-actions two-round invariance

Under Theorem 1's assumptions, if every non-focal player makes the **same future physical choices** as in the baseline trace, and the focal player returns `a` on round `r+1` and thereafter makes the same physical choices as baseline, then every round's target and the final win/loss status are exactly invariant. **Proof:** round `r` is invariant by Theorem 1. On round `r+1`, both `a,b` are still below the target, so all singleton counts at or above the target are identical. After these two rounds, the focal hand is exactly the same multiset as in baseline, as are all other hands. The remaining frozen physical action sequence is therefore feasible and advances identically by induction. QED. `frozen_action_swap_trace()` independently checks this invariant with the original source's external physical replay, without making it a playing policy.

**Bayesian caveat discovered by skeptical experiments:** The incumbent FOUR/FIVE/SIX endgame posteriors sometimes **correctly reject** an altered opening, since it could never have been produced by the incumbent's unmodified prearranged strategy. Such a failed reactive replay is evidence that the existing decoder **cannot simply be reused** after signaling. The experiment separately counts these failures instead of silently substituting invented probability mass or treating them as game losses. Even when a reactive replay succeeds, its posterior may be silently miscalibrated under the modified opening, so such outcomes are diagnostics only, not a new champion comparison.

**Important non-theorem:** Equal multiset of two early discarded obsolete cards does **not** imply equal later target, nor equal victory probability. At round `r+1`, other players may react differently to the first attributed public card, and they may react differently again afterward. The prior constructed timing beacon **uses** precisely that communication channel to alter terminal actions. Therefore it would be an error to call the complete swap globally cost-free merely because both cards are obsolete.

## Three nested opportunity classes

1. **Physical inventory upper bound:** at start of a live round `r` with a later turn remaining, a seat holds at least two *distinct* values below `t`. A special subset holds both `1` and `2` with `t>=3`. This requires no opponent-card observation in the definition; the retrospective auditor counts it from complete physical hands and legal public plays.
2. **Already scheduled two-card reorder:** the frozen baseline policy in fact spends two different obsolete numbers at rounds `r,r+1`. That gives an unchanged *two-card multiset* signal if the public convention could nominate that time and seat.
3. **Downstream-safe reorder:** source-engine replay of the alternative order yields equal counting progress and no harmful later strategic responses. This is an *empirical property of the full existing policy*, not implied by the first two classes.

An external diagnostic cannot promote a new strategy based on class (2) or (3) without constructing a predeclared deterministic sender/receiver policy, independently validating legal information flow, and measuring population win rates with new paired holdouts.

## Experimental protocol

Run `python timing_channel_capacity.py PLAYERS START COUNT` separately for 4, 5 and 6. All use the original `game.play(..., cards_per_turn=1)`, publicly attributable moves, 30 physical cards with three copies per value, and their own variant incumbent: `DualLateFour(reference_four(),1)`, `ConditionedFifth(actual_shield(5))`, and `ConditionedSpareSix(actual_shield(6),"high")`. The initial card counts are 8/8/7/7, 6x5, and 5x6 respectively. The source engine stops a seat when its hand is exhausted; no speech or private-hand exchange occurs.

For every frozen baseline game the outside auditor counts all potential windows. To avoid favorable ex-post selection, *the earliest* scheduled obsolete reorder is selected for one counterfactual replay per deal. That alternate replay forcibly swaps only the focal two public cards; the other seats continue the same pre-agreed policy. All paired comparisons are within their own count, on identical physical seed. Print rescues, regressions and uncertainty only among the selected retrospective set, without claiming a meaningful population policy effect. In particular, an observational signal capacity is not a realized communication gain.

## Wild hypothesis ledger

- **H68**: Prearranged card-order codes can circumvent identical-public-history impossibility. **Proved possible in constructed FIVE/SIX worlds**, no general win claim.
- **H69a**: Existing competitive policies naturally create abundant two-obsolete-card timing windows. **To be tested** by the source-engine capacity census. If rare, this sharply constrains a low-disruption timing-channel research direction.
- **H69b**: Even when both cards are obsolete, the second round and final outcome are invariant to their swap. **Not a general theorem; explicitly falsifiable** because all future policies may condition on attributable public history. The source-engine diagnostic measures possible reactive changes; stale Bayesian models that reject the changed history are counted separately.
- **H69c**: A privately chosen, publicly nominatable early timing code could improve FIVE/SIX endgames despite consuming otherwise useful cards. **Untested**. If the low-cost census is negligible, explore a genuinely costly channel with explicit information-value and opportunity-cost modeling, rather than pretending the signal is free.

## Research integrity

The census observes hidden physical state only **outside** playing policies; it does not hand it to a player. Any future candidate must be implementable from each player's private hand, public attributed history and the prearranged protocol. Never insert the external oracle inside a playing policy. Physical-copy weighting, no post-deal discussions, and different variant hand sizes remain mandatory. Claims about exact temporal effects are separate from observed frequencies and uncertainty. No claim about the three-player two-card variant is needed here.
