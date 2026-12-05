# Cross-basin public seed-ensemble theorem for FIVE STANDARD (H91)

**Status:** exact *conditional expected-value theorem* for a hypothetical
public-team coordinator. Not an empirical champion, not per-deal dominance,
and not a human-friendly protocol. Confirmatory comparisons must remain
independent of development selection.

## Constructive protocol

After four simultaneous attributable rounds in FIVE, each seat has exactly
two private cards. No player sees an opponent's cards or talks about the
deal. Everyone has seen the same four-round public transcript and knows the
same deterministic protected opening policy.

Define two *entirely public* contingent terminal team plans:

- S: \`public_team_plan_five(history, "best", 3, "shield")\`, the
  independently confirmed champion, initialized from the sound shield.
- C: \`public_team_plan_five(history, "best", 3, "conditioned")\`,
  initialized instead from the older ConditionedFifth terminal policy.

Both use identical protected first-four-round policies. Their physical
posterior is therefore the identical set \`W(h)\` of complete compatible
unplayed deals, with exactly identical physical-copy multiplicity weights.
Locally possible hypothetical private pairs that do not extend to a complete
deal have zero global mass and cannot change the comparison.

Let \`U_h(T) = sum_{w in W(h)} multiplicity(w) * win(w,T)\`
be the exact posterior-weighted terminal victory numerator. On each public
history h every player deterministically chooses S if
\`U_h(S) >= U_h(C)\`; otherwise chooses C. Ties choose the established
champion S. Every player reconstructs exactly the same team action table,
then uses only their *own* remaining pair as the lookup key.

**Theorem:** for every physically reachable public history h and positive
conditional posterior mass, this public team choice E satisfies

    U_h(E) = max(U_h(S), U_h(C))
           >= U_h(S)
           >= U_h(shield),
    U_h(E) >= U_h(C) >= U_h(ConditionedFifth).

The right-hand inequalities for each seed arise from exact serial coordinate
ascent starting with that seed's unmodified full contingent table. The
left-hand inequalities are elementary selection by the *identical* exact
objective. Both are weak inequalities; strict superiority may fail. If h has
an exhausted indispensable future value, all winning numerators are zero;
the policy abstains and follows the shield's legal default.

This proves **conditional expected-win noninferiority to the new
shield-initialized champion AND to the older conditioned incumbent,
simultaneously**, unlike the old champion's theorem which guarantees the
inequality only relative to shield. The proof does not say E beats S on every
particular physical deal, nor that either table is globally optimal.

## Skeptical boundaries

1. The posterior must be identical for both plans. Source checks physical
   mass equality and fails loudly if it differs; source proof uses matching
   actual opening policies and only skips zero-mass imaginary local types.
2. The score is a sum of **physical-copy weighted** outcomes, not a sample
   model or data from the actual hidden hands.
3. All public score comparisons must happen *before* the actual private
   lookup; choosing based on the true full deal would be cheating.
4. Selecting the larger posterior score may produce real individual-game
   regressions. Finite paired samples can deviate from expected inequalities.
5. The two source plans are coordinate-ascent local optima seeded from
   different policies. Comparing them is a nonconvex, two-basin strategy,
   and no global optimum is asserted.
6. This construction applies to five-player equal 6/6/6/6/6 initial hands.
   FOUR has 8/8/7/7 and SIX has a larger posterior, so neither is silently
   covered by this theorem.

## Experiments

[Implementation](public_seed_ensemble_five.py) and
[skeptical tests](test_public_seed_ensemble_five.py) audit the public-only
score, true local hand support and original game replay.

The public-seed ensemble has **no independent empirical promotion** yet.
Its mathematical theorem is exact conditional on the audited source model;
the candidate's actual victory rate must be tested on independently frozen
paired physical deals before replacing the confirmed FIVE champion.
