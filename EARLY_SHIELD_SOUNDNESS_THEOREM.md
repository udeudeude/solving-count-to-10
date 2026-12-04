# Why the conservative early-shield FOUR absence decoder is sound

This theorem concerns FOUR STANDARD, the `early_shield_sound_four.py`
implementation. It is **not** a statement about `EarlyShieldRawSafe`,
which deliberately retains an obsolete inverse-choice model.

## Public possibility test

At a round with current target `t` and `A` active seats, define a
*remote protected singleton* as any value `v >= t+A` for which exactly
two physical copies have already appeared in the attributable public
history. (If any uncounted value was already revealed three times, the
configured early shield is inactive because the game is already lost.)

The actual shield can change an ordinary selected card only when the
player holds such a last `v`, has a different available value, and the
ordinary policy would have chosen `v`. Those private conditions are
unknown to observers. But the **public existence** of at least one
protected singleton is a necessary condition for *any* shield override.

The conservative decoder therefore discards *all new inverse-choice rank
deductions* for every publicly attributable play on rounds where such
an override **might** have happened. It keeps earlier already-proven
absence facts. This is deliberately more conservative than checking
whether an observer thinks a particular player's move is ordinary.

On rounds with no publicly possible shield, the playable choice is
exactly the previously established SelectivePrefetch/Four ranked clock,
including the private target-monopoly and late plurality overrides.
A publicly revealed `target+1` with two earlier copies remains
ambiguous because of the successor-prefetch convention, so even on
these rounds its inverse-rank deduction is suppressed. For other moves,
the earlier [rank absence theorem](RANK_ABSENCE_THEOREM.md) and
[prefetch ambiguity correction](SINGLETON_PREFETCH_THEOREM.md) apply.

## Induction over the public transcript

Initially every player's absent-number set is empty and sound.

Suppose all absent facts through round `r-1` are true. Ownership of
each value in round `r` is reconstructed deterministically from
the public target, the round index and those sets. If an early shield
is publicly possible, no new absence fact is added. Otherwise the
shield **cannot** have happened, and the existing rank and prefetch
inverse-choice arguments show that every newly inferred absence was
really absent from the revealing player's private residual hand.
Removing played cards cannot invalidate an established absence.
Therefore the resulting sets remain sound at the end of round
`r`. Induction proves every decoder-produced absence is truthful.

The players need only the common publicly attributed plays, their
own hands for selecting cards, and the pre-agreed convention. This
proof does **not** require any player to inspect another hidden hand.

## What this theorem does not prove

It does **not** prove the sound strategy is pointwise superior to
WitnessedPrefetchFour. The conservative decoder may suppress informative
rank deductions on a round where no shield actually happened. This can
change choices on games the baseline could have won. The two frozen
50,000-game FOUR comparisons empirically measured **137 such paired
regressions**, outweighed by **774 rescues**.

By contrast, the raw base-preserving wrapper is pointwise
non-regressive but can produce false inferred absences. Its overall
game actions remain legal; treating its inferences as **certain
certificates** would be unjustified. Soundness, legal play,
no-regret dominance and winning probability are four distinct
properties.

[Independent physical validation](https://github.com/udeudeude/solving-count-to-10/actions/runs/47428828362)
observed zero false sound-policy absence claims in 250 physically
replayed FOUR deals from each of two prospectively frozen cohorts.
The induction is the logical justification; the audit is an
independent check of the implementation against the theorem.
