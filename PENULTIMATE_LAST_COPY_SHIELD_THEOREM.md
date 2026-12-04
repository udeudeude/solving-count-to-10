# Penultimate last-copy shield: a pointwise non-regression theorem

**Scope:** Hunter's Count to 10, standard simultaneous one-card play, four, five, or six players, 30 physical cards (three copies of each value 1 through 10). This is a proof of *weak dominance over a fixed incumbent* for a particular modification, **not** a claim of optimal coordination or of a strictly positive win-rate effect.

## Exact one-round counting-capacity lemma

Let the public current target be `t` and let `A` active seats each reveal exactly one card simultaneously. At most `A` distinct successive values can become counted in this round, so no value `v >= t+A` can become counted in this round. If exactly two of the three copies of `v` were publicly spent in earlier rounds, revealing the remaining `v` now removes its last copy before it can ever count. No future play can repair this; terminal victory becomes impossible.

The bound is sharp: `A` plays `t,t+1,...,t+A-1` count their final value in one round.

An independent exhaustive enumeration of **all physically frequency-compatible simultaneous reveal sequences** of `A` cards containing one final `v=t+A`, with all other seats forbidden to play that sole remaining `v`, found **zero** counterexamples over 4,374 (A=4), 32,760 (A=5), and 234,720 (A=6) such ordered tuples. This enumeration audits the lemma's boundary, not full physically possible game histories. Local audit script at the time of discovery was independent of the repository simulator; the algebra above is the actual proof.

## Pointwise non-regression theorem

Fix any deterministic legal incumbent strategy `B`, which uses only the seat's own hand and public attributed history. Define a shielded strategy `S`: choose the same card as `B` except when all of the following hold: (1) this is the penultimate decision round; (2) the seat holds exactly two *distinct* cards; (3) the incumbent would play `v >= t+A`; and (4) exactly two copies of `v` already appear in public history. In this case `S` plays the **other card**.

For the four-player unequal-hand distribution, the penultimate round is at public history length six: every player is still active, two have two cards and two have one. For five players it is length four (all five hold two); for six players it is length three (all six hold two). After this round, every remaining player holds one card, so no further strategy choice exists.

**Proof:** Couple `B` and `S` on one initial physically valid deal. If their transcripts never diverge, they have identical outcomes. Otherwise consider the *first divergent simultaneous round*. Earlier public histories are identical. All baseline choices in this round are evaluated from those histories and the same individual private cards, so at least one changed seat would have played the final copy of some `v >= t+A` under `B`. By the counting-capacity lemma, `B` now loses with certainty, regardless of what the other players simultaneously reveal and regardless of all future strategy decisions. Therefore, on every deal, **`win_B => win_S`**. This proves zero possible regressions under correctly executed rules, without any distributional assumptions and without requiring that the alternative card be good.

Restricting the intervention to the penultimate round serves a second purpose: earlier choice conventions and all opening likelihoods remain unchanged, so the existing four-player public inverse-action decoder and the five-/six-player exact Bayesian continuations keep their preconditions. The remaining round is compulsory. The proof itself applies more broadly, but an early intervention cannot be grafted onto an exact posterior or inverse-action decoder without verifying its model.

**Protocol boundaries:** Every seat plays one card; no communication or private hand disclosure after dealing; attribution of public actions is maintained; initial unequal hand sizes are preserved. The runner and its physically independent transcript replay are in [last_copy_shield_standard.py](last_copy_shield_standard.py); skeptical tests in [test_last_copy_shield_standard.py](test_last_copy_shield_standard.py).

## Empirical test, with prospective holdouts

The theorem guarantees no losses relative to each frozen count-specific champion, but **not** that actual rescues occur at useful frequency. Test FOUR against [WitnessedPrefetchFour](selective_prefetch_standard.py), FIVE against [FifthFive](fifth_five.py), SIX against [BestValueFourthSix](best_fourth_six.py). Count paired rescues and regressions, report each count separately, physically replay sampled deals, verify unchanged openings and that every changed baseline card satisfies the fatality predicate. Inspect whether newly rescued deals were actually publicly viable before the intervention. Freeze new seed ranges before reading holdout results. Never promote a simple-clock transfer to an advanced five- or six-player champion.

## Unorthodox hypothesis ledger

1. **A purely local action replacement can be provably non-regressive despite incomplete information.** **Proved for the defined shield**: the replaced action has zero possible terminal success, so no counterfactual opponent-hand knowledge is required.
2. **A safe improvement must select the best alternative.** **False for weak dominance**: any *legal different card* is enough to avoid turning an incumbent win into a loss, although not necessarily to obtain a win.
3. **All visibly fatal last-copy throws are recoverable mistakes.** **Not established and generally false**: many states are already unwinnable because another required value is exhausted, or other seats' cards prevent unique target progress. A public opportunity count is not a rescue count.
4. **An early no-regret guard can be added to a fixed Bayesian strategy without recalibration.** **Unverified and unsafe as a modeling assumption**: future inferred opponent-hand likelihoods can become inconsistent if the changed opening action is not explicitly conditioned upon.

The relevant interval for empirical champion selection is the **paired** difference in terminal wins; exact dominance is a separate proof.
