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


## Exact first-round scarcity lemma and a policy-change upper bound

For a uniformly shuffled physical thirty-card deck dealt cyclically among
`n` seats, fix a number `v` with its three distinct physical copies.
Let seat hand sizes be `s_1,...,s_n`. The probability that some single seat
starts with all three copies is exactly

```
P(all three v copies in one hand)
    = [sum_i choose(s_i,3)] / choose(30,3).
```

Each possible triple of physical deck positions has equal probability.
For each seat, `choose(s_i,3)` of those triples lie entirely inside that
seat's initially dealt positions; events for different seats are disjoint.
The probability formula follows by counting.

For the STANDARD variants:

| players | initial hand sizes | exact ratio | probability |
|---|---|---:|---:|
| 4 | 8,8,7,7 | 182/4060 | 4.4828% |
| 5 | 6,6,6,6,6 | 100/4060 | 2.4631% |
| 6 | 5,5,5,5,5,5 | 60/4060 | 1.4778% |

At round zero the current target is 1 and no copy is publicly discarded.
The *only* certificates added by increasing horizon 1 to horizon 5 are
complete private ownership of card numbers 2,3,4,5. If none of these four
numbers has all three copies in any single player's starting hand, the
two policies' round-one choices are IDENTICAL for all players because their
target-owner priority and full fallback ordering are identical.

Thus the union bound proves that the fraction of deals on which a
first-round decision **could** differ is at most four times the above
single-number probability:

- FOUR: 17.9310%;
- FIVE: 9.8522%;
- SIX: 5.9113%.

These are intentionally loose bounds, since even some deals with a monopoly
would select the same card anyway. They do not apply unchanged after the
first round: published removals allow much more common private certificates.
They also do not assert any bound on the total effect of later-round
horizon changes.
