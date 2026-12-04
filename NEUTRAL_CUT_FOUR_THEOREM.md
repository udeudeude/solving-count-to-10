# Inference-neutral private cut: rescuing last copies without corrupting FOUR public knowledge

Date: 2026-12-04. FOUR-player STANDARD, one card per active seat.

## Theorem (pointwise weak dominance and sound action decoding)

Consider the established FOUR `EarlyShieldSoundSafe` team policy and its
`PrefetchAwareRankedClock` public inverse-choice decoder. On a round with
target `t`, suppose a player would ordinarily reveal the **final third
copy** of some future value `v>t`, all earlier copies being publicly
attributed, and the player possesses all remaining copies of one
indispensable predecessor `k<v`. Then the original move is fatal:
`k` cannot appear concurrently because that seat alone holds all
remaining copies and elects to play `v`. The counting frontier cannot
pass `k` to count `v`; all copies of `v` are exhausted.

The **inference-neutral private cut** restricts replacements to two
particular predecessors, using prearranged priority:

1. `k=t` when that player has all remaining current-target copies;
   replace `v` with `t`.
2. Otherwise `k=t+1` when exactly two copies of `t+1` have already
   appeared and the player owns its final copy; replace `v` with
   `t+1`.

Both replacements are legal. The original action is irreversibly losing,
so *the first divergence* between the new and previous policy proves
the previous policy loses that deal. The new policy can never turn an
original victory into a defeat, regardless of subsequent decisions.
This is pointwise weak dominance, not just a statistical tendency.

**Crucial public-soundness observation:** the FOUR rank decoder has
always refused to infer missing lower assigned values from the symbol
`t`, because its horizon is one. The singleton prefetch
convention also already refuses inverse-rank deductions from a
`t+1` reveal when two prior copies of `t+1` were shown. These are
*exactly* the newly emitted action types. Therefore, when an override
occurs, the decoder does not silently misinterpret its new signal as
an ordinary ranked choice; when no override occurs, the earlier
`EarlyShieldSoundSafe` action model holds. Publicly sound negative
certificates remain sound by induction. The implementation independently
audits every such certificate against physical residual hands outside
the playable policy.

A further exact mechanistic fact: choosing the current target under
the first rule guarantees it appears **once** in the round; only that
player has any copies. A successor signal under the second rule
guarantees one appearance of `t+1`. Whether that value *counts* still
depends on whether the round simultaneously counts `t`. This
separates a proof of singleton revelation from a proof of success.

## Why this rule is genuinely new

The previous sound early shield protects only physically last
`v >= t+active_seats` and may reject an override for an earlier v.
The new certificate applies to **any** last `v>t+1`, even a value
close enough to be counted in a full consecutive simultaneous round
in the absence of a private monopoly. The policy can therefore save
games that capacity shielding alone cannot save. A plain target
monopoly correction was independently null on 60,000 FOUR games
(development 10,000 and two 25,000 holdouts), likely because earlier
private-target certification already handles many such situations.
The private immediate-successor cut changes moves on new states.

## Precommitted experiments

The [frozen physical trial](.github/workflows/neutral-cut-four.yml)
includes a 15,000-deal development cohort 420400000, and separate
untouched 25,000-deal cohorts 421400000 and 422400000, with the policy
and seeds committed before any outcomes. Each arm uses the
original physical source engine and exactly the same hands and seeds;
a separate auditor checks the first changed action is a fatal third
copy, both source transcripts are physically valid, and the public
absence decoder never asserts a missing card which a seat holds.

Development is **not** an independent championship claim. The
prospective holdouts must be retrieved and checked separately, then
counted together with pairing and uncertainty.

## Wild hypothesis ledger

1. Private numerical monopolies can make *nearby* last-copy sacrifices
   certainly fatal, beyond the earlier round-capacity obstruction.
   **Proved.**
2. Publicly sound rank inference must be discarded whenever another
   private override is added. **False** when the only new symbols are
   already excluded by that decoder.
3. Emitting an immediate successor singleton always advances by two.
   **False:** target may fail to appear uniquely that round. The new
   rule guarantees a singleton successor, not target progress.
4. Prior pointwise protection against *distant* copies exhausts
   available no-regret card substitutions. **False**, by this
   private-monopoly cut.
