# Per-seat impossibility certificates restore valid rank information under early shielding

Date: 2026-12-04. FOUR-player STANDARD, one simultaneous card per active seat.

## Proposition (exact)

At decision round `r`, let `t` be the publicly known target and
`A` the number of active players. Let `S` be the set of future values
`v >= t+A` for which exactly two of the three physical copies have
already been shown. Suppose a particular player `p` has publicly sound
certificates establishing that they do not hold **any** value in `S`.

Then the distant-last-copy early shield **cannot alter** player `p`'s
ordinary planned action on this round, even if another player might
activate the shield on this same public round.

The same conclusion holds when player `p` has one physical card left
(the standard shield requires a distinct alternative) or the public
history already includes all three copies of any uncounted required
number (the configured shield is inactive).

## Proof

A shield override requires the ordinary action to equal some `v` with
two prior public reveals and `v >= t+A`, and it requires the acting
player to have a distinct private alternative. Hence that player must
physically possess a member of `S` immediately before revealing.
The player's certified absence from every member of `S` rules this out,
so their choice equals the original, unshielded prearranged choice.
The previous inverse-rank rule can therefore be applied to this
player's attributable play, subject to the **independent** known
target+1 singleton-prefetch ambiguity.

The proof is local to a seat and a single round. It uses neither hidden
opponent hands nor the identity of who actually shielded. Starting with
empty certificates, reconstruct the public owner map before each round;
suppress rank inference only for seats where shield activation remains
possible; update certified absences for other seats. Induction carries
soundness to all later public rounds.

## Practical distinction

The earlier conservative decoder [EARLY_SHIELD_SOUNDNESS_THEOREM.md](EARLY_SHIELD_SOUNDNESS_THEOREM.md)
suppresses **everyone's** rank deductions whenever *any* distant
third-copy action might be shielded. This is sufficient but unnecessarily
strong. The new [per-seat decoder](personal_shield_rank_four.py) restores
those deductions precisely when the absence certificates already
exclude every protected value in that seat, or its private hand is
compulsory. Its soundness follows from the proposition; its strategic
value must be determined empirically.

Neither the proposition nor additional truthful certificates imply
higher win probability. More accurate information can change public
ownership schedules and thereby cause new collisions or losses.
The policy is legal and uses only the current acting player's cards,
the full attributed public transcript and the agreed code.

## Frozen falsification / confirmation

[Workflow](.github/workflows/personal-shield-rank-four.yml) contains
source-engine skepticism, a distinct 15,000-deal development cohort
(seeds 399400000..399414999) and two prospectively fixed 25,000-deal
holdouts (401400000..401424999 and 402400000..402424999).
All compare the new decoder against the established WitnessedPrefetch
reference and the prior conservative sound shield **on identical deals**.
The workflows physically replay the first 250 sampled games per
independent cohort and verify every per-seat public absence against
the actual remaining hand *outside* the playable policy.

Do not promote on extra inferred facts alone. Report paired terminal
rescue and regression counts and explicit uncertainty.

## Counterintuitive hypothesis ledger

- Public statements about **lack of a card**, although each originates
  from private choice behavior, may eventually certify a player's
  *inability to activate a safety override*. This is a second-order
  inference from a previously inferred negative fact. **Proved.**
- More such sound second-order statements must yield a better strategy.
  **Unproved; the frozen paired experiment is designed to test this.**
- A public round permitting shielding means every seat's behavior is
  ambiguous. **False:** seat-local certificates may rule it out exactly.
