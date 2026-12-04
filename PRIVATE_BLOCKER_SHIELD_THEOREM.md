# Private monopoly blocker theorem: a stronger loss certificate than round capacity

2026-12-04. FIVE/SIX STANDARD, one simultaneous one-card reveal per
active player. Also mathematically applicable to FOUR with a separately
reconstructed public inverse-choice decoder.

## Theorem (exact, information-respecting)

Let the current target be `t`, and let `v>t` be a card that a player
is about to reveal. Suppose exactly two copies of `v` are already
publicly shown, so the selected copy is the third and last. Suppose
the same player also privately holds **every surviving physical copy**
of some number `k` satisfying `t <= k < v`:

`hand.count(k) == 3 - publicly_shown[k] > 0`.

Then revealing `v` **makes team victory impossible**, even when `v`
is so close to the target that it could otherwise fit in the current
simultaneous round's counting capacity.

## Proof

The player plays one card and has chosen `v`, not `k`. Because
every physical unrevealed `k` is in that player's hand, no other
player can reveal `k` during this simultaneous round. Hence `k`
does not count. The consecutive counting frontier cannot advance
past `k` to count `v>k` this round. All three copies of `v` have
now appeared without `v` counting. No later round can count `v`,
so victory is impossible. QED.

This is a **private Hall-type obstruction**: one seat simultaneously
controls all supply of an indispensable preceding value and attempts
to spend the sole surviving copy of its successor. The proof requires
no knowledge of teammates' hidden hands, only an exact deck
multiplicity, that seat's own hand and public attributable plays.

## Safe intervention and relationship to prior work

Define a prearranged wrapper that obtains the established policy's
one-card action. If it satisfies this fatal condition, play the
*smallest certifiably monopolized blocker `k`* instead. Otherwise
leave the action identical.

At the first round where wrapper and base differ, the base would have
made the fatal move described above, because both shared the entire
preceding public history and all private residual hands. Thus the base
could not possibly win that deal. No continuation, however poor, can
turn a base victory into a loss. This proves **pointwise weak dominance**,
not a positive gain by itself.

The new private blocker provides a *complementary additional certificate* to the
former [distant last-copy theorem](EARLY_ADVANCED_SHIELD_THEOREM.md):
the old `v >= t + active_seats` condition proves `v` uncountable
from round capacity alone. The new private blocker condition can rule
out counting for `v < t + active_seats`, where round capacity by itself
leaves counting possible.

For FIVE and SIX, [implementation](private_blocker_shield_standard.py)
wraps the independently tested `AdvancedEarlyShield(..., "obsolete")`,
which itself wraps FifthFive/BestValueFourthSix. After an altered
opening, posterior exceptions are explicitly handled by the existing
legal own-hand fallback. No teammate hidden hand is inspected.
The two exact non-regression results compose transitively.

FOUR's current inference relies on knowing the inverse of the ordinary
card-selection convention. Adding another private override changes
that inverse. A raw wrapper could remain a *legal* no-regret policy but
would invalidate existing claims of sound public-ranked absences.
A properly recalibrated FOUR decoder requires separate work.

## Prospectively frozen test

[Workflow](.github/workflows/private-blocker-standard.yml) executes
skeptical physical source-engine replay, independent comparisons
against the two advanced champions and the prior obsolete early
shield, and checks the *first divergence* against the precise private
monopoly theorem.

Development: FIVE 800 seed 410500000; SIX 250 seed 410600000.
Untouched independent holdouts: FIVE 2500 each seed 411500000,
412500000; SIX 750 each seed 411600000, 412600000. No hand leaks
from the external auditor into play.

Report actual terminal rescues, regressions, uncertainties and first
witnesses separately for each count. A correct no-regret theorem with
zero rescues is not a new empirical champion.

## Unorthodox ledger

1. **One can prove a team loses without seeing teammates' cards by
   finding a private cut in required-number supply.** Proved.
2. **The only dangerous final-copy waste is too distant to be counted
   in the current round.** False: nearby `v` can be blocked by a
   privately monopolized earlier `k`.
3. **Playing a card known to be fatal is harmless if the policy's
   Bayesian posterior recommends it.** False for guaranteed fatality;
   a posterior cannot rescue a mathematically impossible continuation.
4. **Replacing every proved fatal move must increase actual victories.**
   Unproved. Terminal comparative trials decide.
