# Public-belief five-seat coordinate-ascent theorem (STANDARD)

**Status:** mathematical proof for a fixed publicly observed, legal, nonterminal
four-round prefix; prospective implementation and empirical performance
require separate verification. This does **not** establish a globally optimal
team strategy or pointwise superiority on every deal.

## Why this differs from five isolated Bayesian optimizers

After four simultaneous rounds FIVE has exactly two unplayed cards per player.
Every player sees the **same attributed public transcript**. They do not see
any other hand. From the original three-copies-of-1-through-10 deck and
the preagreed, deterministic protected-opening policy, they can independently
enumerate precisely the same set of *hypothetical* compatible allocations of
the ten residual physical cards. A shared map can prescribe a card for
**every possible private pair of every seat**, without needing to know which
pairs the actual players hold.

For a residual-value partition W=(H_0,...,H_4), assign the physical multiplicity

    w(W) = product_{p=0}^4 [choose(available_a, 2) if a=b
                             else available_a*available_b],

with counts successively removed from the pool. Retain a partition if all
five local hands explain their owner's attributed opening plays. The exact
winning outcome F(W,A) of a joint penultimate action A follows the source
rule: a number counts iff it appears exactly once; count consecutive targets
until the first missing target; then play every seat's remaining final card
and count consecutive targets again.

Let T_p(H) be seat p's publicly specified action for hypothetical hand H.
The posterior-weighted team objective is

    U(T) = sum_{W compatible} w(W) F(W,(T_0(H_0),...,T_4(H_4))).

The denominator sum w(W) is independent of T because all candidates share
the identical four-round opening.

### Proven monotonicity

Fix the other four seats' complete tables. For a particular p and possible
local pair H, changing T_p(H) affects **only** the worlds in which p has H.
The exact objective difference is the sum of w(W) times the difference of
the two final outcomes over those worlds. A strictly positive sum licenses
a change; a nonpositive one preserves the incumbent action. Two different
pair entries of the *same* seat concern disjoint sets of worlds, so changing
all positive entries of that seat in one batch is safe. Then move to the
next seat and recompute with the previous seat's **new table**.

Consequently a full ordered pass through the five seats weakly increases U;
repeated ordered passes remain weakly increasing, irrespective of initial
policy, chosen public seat order, or duplicated private card values.
Starting from the sound shield's own table guarantees **conditional expected
noninferiority to that shield** for every transcript with positive posterior
mass. It does NOT guarantee noninferiority to ConditionedFifth or the global
omniscient terminal ceiling, and it admits physical-game regressions.

All updates are mathematical *planning*, not between-player communication.
Each actual player subsequently chooses exactly one card from their own
remaining pair using the same public table. Unequal deal sizes do not arise
in FIVE's 6/6/6/6/6 allocation; FOUR's 8/8/7/7 situation is deliberately
not passed to this implementation.


### Stronger champion-initialized corollary

The previously independently supported `ConditionedFifth` strategy has the
**same first four rounds** as the protected shield. Therefore the public
posterior and all of its physical weights remain identical. Initialize every
hypothetical seat/pair table entry to `ConditionedFifth`'s own deterministic
terminal response, not merely the shield response, and apply the same serial
coordinate improvements. The resulting complete public plan has
**conditional expected win probability at least as large as ConditionedFifth**
for every attainable four-round history. This is stronger than the initial
shield-only theorem, but remains an *expectation* guarantee and may lose a
particular physical deal that ConditionedFifth would win.

For each public history independently compute three-pass forward and reverse
seat-order plans. Publishing the plan with the **higher exact weighted score**
(and taking forward in a tie) is another legal public optimization: the
choice is based entirely on the shared posterior, not the actual private deal.
It cannot decrease conditional expectation relative to either individually
optimized three-pass order. Finite coordinate ascent need not find the global
optimum, and these theoretical inequalities do not establish a detectable
population gain without sufficiently large independently frozen comparisons.

### Skeptical hazards

1. Do not build the posterior using the obsolete unprotected opening policy;
   its support can exclude an actual compatible physical world.
2. The starting action table and compatibility test must use the identical
   protected opening; any *late* assertion of absent ownership must not be
   treated as a valid physical constraint.
3. Counting a pair of equal values twice as distinct actions is wrong.
   Choices between indistinguishable values cannot improve U.
4. Updating all five seats from *stale* differences is **not** monotone.
   Recompute after each seat's table changes.
5. A strictly increasing U may still be associated with fewer wins in a
   small realized cohort. Holdout confirmation is separate from this proof.
6. Enumeration and lookup need only attributable public plays, one's own
   pair, the deterministic policy, and known deck composition. The external
   simulation auditor alone may see the actual whole deal.

**Source:** [public_team_five.py](public_team_five.py);
[independent skeptical tests](test_public_team_five.py).
**Experimental status:** development experiments are comparisons, not
confirmation, and cannot promote a champion without independent holdouts.
