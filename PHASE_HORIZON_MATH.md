# Horizon-switch public-information invariant (STANDARD 4/5/6)

## Proposition (proof, not an empirical winning-rate claim)

Fix a simultaneous one-card STANDARD game with the 30-card physical deck,
attributable public actions, and a deterministic publicly agreed designated
target owner. At each round, the designated owner chooses the current target
whenever they privately hold it, **ahead of** all exceptions, including
monopoly certificates. Other players' decisions may depend on their own hands,
the public transcript, and a publicly agreed changing certificate horizon.

If the designated target owner plays a number other than the target in a
particular round, that owner cannot hold the target after that round.

**Proof.** Before the simultaneous reveal, the owner would have chosen the
target if present. Because a different card was revealed, they lacked it
at that time. Only cards are removed from hands, never added. Their absence
of the target therefore persists. The inference uses only who played what,
the target before the round, and the public owner rule. No hidden opponent
hand appears in the inference. QED.

Under `PublicInference(kind="owner_certificate")`, the target-owner branch
precedes the certificate branch. Therefore this proof remains valid when
certificate horizons switch by public round number: the change cannot
invalidate the target-absence inference. `test_phase_horizon_standard.py`
independently reconstructs true remaining hands after each published round
solely *for audit*, checking soundness on 4-, 5-, 6-player deals (including
unequal four-player hand sizes).

## What does NOT follow

1. The inferred absence says nothing about unplayed copies held by other
   seats. It does not guarantee that a newly nominated seat has the target.
2. Changing the horizon changes which non-target cards each seat reveals,
   which in turn changes the *likelihood* of possible hidden-hand histories.
   Existing exact Bayesian posterior calculations for fixed opening policies
   cannot be transplanted into this policy without recomputation.
3. Safe private monopoly certificates ensure no collision with the certified
   card, not that the card contributes to a consecutive run. A dynamic
   horizon can therefore improve or harm win rate; only frozen holdouts
   determine the direction and magnitude.
4. This proposition does not prove an optimal certificate horizon, a
   mathematical dominance relation between phase schedules, or that
   humans will apply a schedule flawlessly.

## Prospective falsifiable study

`phase_horizon_standard.py` compares 24 asymmetric two-phase horizons
(early/late each in {1,3,5}, unequal, switch in {1,2,3,4}). Selection uses
1,200 training deals per count. Two selected schedules per count are tested
against a constant-horizon control and each count's established simple
reference on two *untouched* 10,000-deal cohorts, all paired within count.
The six-player redesigned ownership book is also included as a simple
control, not fused with an incorrect Bayesian endgame.

Potential counterintuitive outcome: widening early certificate horizons
could help by pushing more supposedly premature future cards into the same
round's advancement chain, even if narrowing them later protects scarce
copies. We test both directions rather than hardcoding this intuition.
