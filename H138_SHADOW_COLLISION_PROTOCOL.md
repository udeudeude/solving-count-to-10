# H138: Can live-legal rank ownership avert simultaneous future-rank destruction?

**Study frozen 2026-12-06 UTC.** This is a *prospective same-prefix shadow experiment*, not a playable full-game champion, because the H129/H127/H126 terminal Bayesian posteriors are conditioned on their existing opening policies. We must not pass modified openings to those posterior engines without recomputing their likelihood.

## Research question and legal intervention

The frozen opening reference for each primary one-card STANDARD count is `OPENINGS[players]` in H134, identical to its champion's first 6/4/3 rounds. For each sampled original physical deal, at each original opening history not already irreversibly doomed by a fully spent future rank, replace each seat's original choice `v` with `alternative(own_hand,target,public_prefix,seat,v,players,mode)`. Every real seat could compute this new choice from its own residual hand, current target and publicly attributable earlier plays, having agreed on the rule before dealing. **The policy function never receives any opponent's actual present or future choice or hidden cards.**

The *offline auditor* reconstructs actual hands only to call this same individual function once per seat, and then compares the proposed simultaneous slate with the original at that *same public prefix*. It does **not** roll forward altered hands or award a game victory. Original history is frozen at subsequent diagnostic rounds, which makes comparisons local but avoids claiming a coherent alternative completed game.

The owner of rank `v` at opening round `r` is publicly `(v-1+r) mod players`. All arms leave current-target choices untouched. Every arm prefers a physically available obsolete rank for a deferral (when applicable).

- `last`: defer a future rank when two copies were publicly spent previously, even if this seat is its designated owner. Otherwise choose a lower-public-exposure alternative.
- `role`: defer a future rank if this seat is not its rotating owner; switch to a privately held owned target or previously unspent future rank where possible.
- `scarce`: same ownership veto only when at least one copy of the proposed rank was publicly spent.
- `fresh`: same ownership veto only when no copy has been publicly spent; specifically targets all-in-one-round triple collisions.

No mode assumes the other players honor or successfully satisfy ownership claims; assignment means a preference convention, not a constraint on where physical copies lie.

## Exact finite diagnostic and limitations

For fixed original prefix, actual hands and the candidate functions, all individual actions are determined and legal; the simulator's simultaneous unique-rank rule computes the new target exactly. Public multiplicities then exactly determine whether *any* unpassed rank has three publicly spent copies. The paired observed changes in this **one-round fatal-certificate outcome** are exact for that intervention. They do not identify the complete game's win probability. A shadow death averted now can reappear later; changing an obsolete card affects the future private distribution; a current-target delay can also cost eventual victories.

The published [H137 offline one-seat repair rate](H137_COMPLETED_RESULTS.md) is an **oracle feasibility ceiling for a different question**, not an attainable performance estimate for these legal procedures. It uses the actual other simultaneous choices; these candidate functions do not.

## Prospective reproducibility

[Implementation](h138_collision_shadow_standard.py) · [skeptical tests](test_h138_collision_shadow_standard.py) · [six independently seeded development cohorts](.github/workflows/h138-shadow-collision-standard.yml).

Use 2,000 fresh deals each at 891400000, 892400000, 891500000, 892500000, 891600000, 892600000. Each original deal is recreated using `game.deal(players,Random(seed))`. The 4-player 8/8/7/7 split and 5-/6-player equal splits are preserved, and the original source engine independently replays selected champion traces. Four arms are evaluated on the **same** physical deals and the same original openings. Do not reuse H135-H137 holdout/diagnostic seeds to select an arm; do not promote from these development samples.

**Predeclared decision standard:** A useful rank-collision lead must show replicated fewer newly fatal opening rounds and should not merely delay progress through a large increase in target regression. Evaluate avoided *and introduced* fatal rounds, changes in immediate public target, and the number of real proposed actions altered. If multiple modes are tried, their best empirical result must be subjected to independent confirmation. A full-game improvement requires a separate policy with posterior reconstruction consistent with its own opening and independent paired holdout victories.

## Unorthodox hypotheses ledger, preregistered

1. **H138a, ownership without enforcement:** Even a rotating public assignment that no seat can enforce might reduce simultaneous rank destruction merely by *discouraging nonowners from spending non-target ranks*. Test `role` versus the unmodified same-prefix opening.
2. **H138b, protect the untouched:** Future ranks with **zero public copies** are the greatest danger in SIX's first round because they can be eliminated by triple simultaneous collision. Test `fresh` against `scarce`.
3. **H138c, conservation can backfire:** A protocol that lowers the number of fatal present-round events may reduce the amount of *target progress* and/or increase public death in other rounds of a coherent alternative playthrough. The shadow test can examine immediate target effects but **cannot** resolve the end-to-end portion; record this as open, not demonstrated.
4. **H138d, variance across group size:** FOUR's later bottlenecks and SIX's earlier triple collisions imply that the same detour could have opposite local effects across counts. Evaluate every count independently.

Champions unchanged pending independently verified full-game evidence: FOUR H129, FIVE H127, SIX H126.
