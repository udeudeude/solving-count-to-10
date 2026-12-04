# Why a nonowner should sometimes play the next number instead of the target

## Exact one-round target-switch lemma (all one-card STANDARD counts)

Fix a public target `t`, a particular player holding both `t` and
a larger number `u`, and **all the other players' simultaneous actions**.
Let `c` be the number of *other* players revealing `t`.

Compare the player's choice `t` against the counterfactual `u > t`.
The target's total multiplicity changes from `c+1` to `c`.

- If `c=0`, playing `t` advances at least one number; switching to
  `u` stalls immediately. The switch **hurts immediate progress**.
- If `c=1`, playing `t` collides at the target and stalls; switching
  to `u` gives the target a unique play and advances at least one
  number. The switch **helps immediate progress**.
- If `c>=2`, both choices stall at the target. The switch **cannot
  affect immediate progress**.

This is an **exact, pointwise theorem** about one player's deviation,
not a theorem of whole-game advantage or the expected value of the
future number. For several simultaneous deviators, apply with caution:
the other players' actions are no longer fixed across comparisons.

The decisive variable is whether *exactly one other player* will play
the target, not simply how frequently target collisions occur. A
decentralized player cannot generally observe `c` in advance. A
useful Bayesian gate must estimate the likelihood of `c=1` versus
`c=0` **from legal private and public information**, and account for
later-round card consumption and multi-number consecutive runs.

## Empirical test: narrow, late frontier handoff (December 4, 2026)

The [reproducible experiment](frontier_handoff_standard.py) replaces an
unappointed player's planned target play with their lowest held value
in `target+1..target+2`, only from zero-indexed round 2 onward.
It **never** overrides a privately provable target monopoly, an
appointed target owner, or any other baseline action.

On two independent new 20,000-deal cohorts per count, FIVE recorded
**12,274 versus 12,186** simple-baseline wins: **+0.220 +/-0.225
percentage points** (approximate paired 95% half-width).
SIX recorded **5,320 versus 5,275**: **+0.1125 +/-0.234 points**.
Both are inconclusive and neither is a replacement for the established
Bayesian computational champion. In particular, FIVE's estimated
interval includes zero by a narrow margin.

A separate 8,000-deal per-count diagnostic records the *first* changed
public round, to avoid pretending later divergent histories are
counterfactuals with identical information. The first change can improve
immediate progress and still cause an eventual regression. Such cases
directly refute the shortcut that optimizing prefix advancement alone
solves the game.

The handoff intentionally studies *simple* policies rather than
reusing an advanced endgame posterior conditioned on the old opening,
which would be mathematically invalid.

**Unorthodox hypotheses ledger H44:** radio-like slot exclusivity
can be improved by transferring a target play into an adjacent
future-number channel *without* a public message. This is mechanistically
possible (the lemma) but a gain in population success is **not
confirmed** here. Next test a calibrated target-other-count
posterior and full-round opportunity cost, not an indiscriminate
sacrifice of target cards.

## Exact conditional expected-progress decision rule

Condition on a player's legal information `I` (private hand and public
attributable history) and on a specified deterministic policy for the
other players. Let `L_old` be the number of consecutive values newly
counted when this player reveals `t`, and `L_new` the same when they
reveal `u>t`, both evaluated against **identical** other-player actions.
Then the pointwise lemma implies the identity

```
E[L_new - L_old | I]
  = P(c=1 | I) * E[L_new | I, c=1]
    - P(c=0 | I) * E[L_old | I, c=0].
```

The `c>=2` worlds contribute exactly zero. Thus the immediate-progress
Bayesian gate is positive only if the first weighted term exceeds the
second. This does **not** establish the best *whole-game* action: actual
victory probability must additionally account for all later compulsory
plays, collisions, and the opportunity cost of consuming `u` now.

As a separate skeptical arithmetic check, exhaustive enumeration of
all other-player one-card announcements from values 1..10, for
targets 1, 5, and 9 in each of 4-, 5-, and 6-player STANDARD, verified
the lemma in **333,000 action configurations** (3,000 FOUR, 30,000 FIVE,
300,000 SIX). This is an exhaustive local-action check, not an
exhaustive enumeration of legal full-deal histories.
