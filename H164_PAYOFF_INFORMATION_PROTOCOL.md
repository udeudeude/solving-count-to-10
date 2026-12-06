# H164 frozen design: payoff-relevant SIX hidden-hand information (2026-12-06)

## Scientific question
H163 established that H155 decreases ordinary Shannon uncertainty about five opponents' remaining pairs, despite H155 failing the 4,000-deal H158 independent victory comparison. Does H155 instead have more *payoff-relevant* ambiguity: two physically possible opponent allocations sharing a seat's exact private observation but requiring opposite actions to win, when teammates hold their frozen public-contingent decision rules?

## Fixed treatments and cohorts
Use only the SIX STANDARD one-card original 30-card physical engine, six labeled 5-card hands. Treatments are unchanged H126 (CorrectedTeamSix(10000,False,2)) and unchanged failed H155 (H155ReserveSix("reserve_pair_crowded",10000,2)), including respective first-three-round opening and exact ORIGINAL labeled-deal posterior. Two fresh development cohorts: seeds 955600000..955600119 and 956600000..956600119, n120 each. No H158 promotional holdout data and no H163 cohorts may be used for selection or tuning. Focused tests and four-, five-, six-player foundational engine tests must pass before cohorts.

## Exact decision-information measurement
For a public three-round history whose compatible hypothetical SIX residual-pair rank-world count is at most 10,000, enumerate ALL compatible six-seat residual-pair rank-worlds. Give each world original labeled 30-card allocation integer mass 6**10 / product over seat,rank factorial(initial count of rank in seat). Verify summed mass matches separately implemented frozen public team plan.

Fix the team's publicly precomputed seat-specific private-pair -> fourth-round action tables. For each seat and own distinct residual pair, evaluate exact two-round victory indicator for taking either card while the OTHER five seats follow their frozen tables. Group hypothetical worlds by seat's own pair and weight. Let A be worlds in which only the first card wins and B worlds in which only the second wins, as weighted integer masses. One-seat payoff-relevant information tax is min(A,B). This equals the difference between optimal fourth-round expected wins with full opponent-pair knowledge and the optimal expected wins using own pair plus public history only, keeping other five seats' choices fixed. Sum across private pairs and seats; divide by six times total world mass. Record pivotality A+B, conflicted pair types A>0 AND B>0, and regret of frozen seat table compared with its local Bayesian best response. These are OFFLINE auditing diagnostics, never information to live policy.

Compare on matched physical deals, primarily where BOTH treatments have physically feasible endgames and both posterior world counts fit cap 10,000. Report n, mean H155-H126 tax in percentage points, approximate paired 95% interval, paired sign counts, and witnesses each direction. Also report all jointly measurable deals. The independent cohorts simultaneously check actual wins, feasible ceilings, public rank-death and exclusions, plus exact Shannon entropy for context. Do not interpret this tax as legal communication, teamwide omniscience, or a causal explanation of H158.

## Independent skeptical checks
- Match public prefixes to original game.play attributable simultaneous history. Verify all 4/5/6 one-card foundational rules including FOUR unequal 8/8/7/7.
- Verify enumerated worlds, integer original labeled-deal mass, independent plan mass and weighted victory score, and that physical residual pairs occur in public tables.
- Synthetic contradictory-world cases verify min(A,B), unanimous decision tax zero, positive fixed-table regret where expected, and pivotal counts.
- No real opponent hands passed into a policy or the public posterior; champion registry unchanged. H164 is a diagnostic, not a challenger.
- Separate mathematical identity, exact conditional calculation, and sampling uncertainty. No strategy promotion.

## Unorthodox hypothesis ledger
H164a: H155 has lower hand entropy but HIGHER decision-specific information tax on jointly feasible measurable states. H164b: tax is lower too; then physical geometry and multi-seat coordination deserve more emphasis. H164c: two optimization sweeps leave some favorable one-seat deviations in public information sets. All falsifiable, and results are developmental diagnostics, not independent victory evidence.
