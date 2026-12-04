# Early advanced posterior-safe fallback: a no-regret counterfactual experiment

This concerns FIVE/SIX **STANDARD**, one card per active seat, all
public reveals attributable. No teammate's hidden cards are inspected.

## Proof of weak dominance

Fix the existing advanced policy B and a wrapper S. On any own-hand/public
history, S tries B's action. If B's exact posterior rejects the history,
S uses an agreed public-history/own-hand lowest-useful fallback. If the
proposed action is the last physical copy of a number
`v >= current target + number of active seats`, S instead plays a
different card from its own hand, if one exists. The wrapper is otherwise
literally B.

At the first simultaneous round on which B and S disagree, previous
public histories and each player's private residual hand are identical.
The baseline's legal choice for at least one deviating player is the third
physical copy of some `v >= t+A`, because no exception was possible on
the unchanged valid baseline prefix. Only A simultaneous cards can be
revealed, so v cannot count during that round, and no copies remain.
Consequently **B cannot win this deal, regardless of anyone's other
simultaneous choices or later behavior**. Thus `B wins => S wins`
for *every* valid physical deal, not only on average. This proof holds
even if the shielded team's later behavior uses a quite different protocol.

Unlike the earlier penultimate-only shield, a first divergence may occur
during the originally Bayesian-conditioned opening. It would be
invalid to pretend the original conditional posterior still exists.
The implementation instead treats a rejected posterior as a *known
model-incompatibility event* and invokes a fixed legal fallback using
only the player's current hand and public target. This does not certify
the original posterior after divergence, but its action remains legal.

## Interpretation

The exact guarantee is one-sided. It does not guarantee any rescues,
and the fallback may be inefficient, although it cannot create a
regression against B once a baseline-fatal action is replaced. Outcomes
must be compared to the advanced FifthFive and BestValueFourthSix
champions, **not** to weaker simple clocks. Strict gain requires
independent paired physical-deal confirmation.

The same first-divergence theorem applies in FOUR but that variant has
ranked public inverse-choice inference: the independent
`early_shield_sound_four.py` policy exists to preserve actual soundness.
Never confuse a legal but possibly *false* internal public inference
with a verified mathematical certificate.

## Predeclared experiment

Before examining this module's development results, freeze:
- Development FIVE 600 deals from seed 391500000, SIX 250 from 391600000.
- Holdout A FIVE 2500 at 392500000, SIX 850 at 392600000.
- Holdout B FIVE 2500 at 393500000, SIX 850 at 393600000.

For every count, evaluate three predetermined replacement rules
(`safe`, `obsolete`, `highest`), not only the one with the most
development wins. Assert zero baseline win regressions on *every* deal,
audit physical one-card traces, and independently locate the first
divergent round and fatal baseline action. Retain rescue seeds, report
paired differences and uncertainty separately per count. An empirical
zero difference is not an advance in win probability, even when
the no-regret theorem is correct.

## Unorthodox hypotheses

1. **After a proof-certified baseline loss, exact posterior consistency
   remains necessary to preserve baseline wins:** false. The baseline
   has already lost in that branch, so *any legal continuation*
   preserves one-sided dominance. Precise posterior modeling remains
   necessary to optimize rescues.
2. **Protecting a remote final copy on an early round must improve both
   advanced variants:** hypothesis, not a mathematical consequence.
3. **A fallback chosen from the residual hand leaks hidden teammate
   information:** false. It is an ordinary prearranged legal own-hand
   policy. Opponent hidden cards enter only the external auditor.
