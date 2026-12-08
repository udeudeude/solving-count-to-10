# H266 FROZEN: public rank-nominator census, FOUR/FIVE/SIX STANDARD

Date: 2026-12-08. This investigation is **observational with one-round physical counterfactuals**, NOT an actual challenger win trial. No posterior-conditioned decision table is changed, and no witness seeds can count as holdout evidence.

## Motivation and counterintuitive hypothesis

H265 [completed original results](H265_COMPLETED_RESULTS.md): FIVE's public rotating owner actually holds one of two surviving target copies 138/205 times (67.3%), against 34/205 (16.6%) for the seat immediately after the last attributed spender. SIX's rotation holds 58/139 (41.7%), while both H265 SIX challenger policies still lost full games. Under uniform policy-blind ownership a randomly chosen seat has the required card with probability at most **2/n** (40% in FIVE, 33.3% in SIX). Thus publicly revealed previous cards may encode **anti-symmetric** information about residual ownership. Unexpected possibility: a *low-coverage* nominee could paradoxically win more by requiring fewer catastrophic non-target substitutions; immediate rank advancement may be a poor proxy for full-game outcome.

The decisive hypothesis to test is **not** simply who holds the rank, but whether forcing a public target mutex improves immediate advancement without consuming irreplaceable successor cards. Test all predeclared nominees with the SAME physical original-deck games, separately for each count. Do not treat retrospective reconstruction as private knowledge available to live players.

## Public-only candidate selectors, fixed before H266 samples

1. H265 rotate: (target - 1 + round_index) modulo player count.
2. Same seat as public previous target spender.
3. Next and previous seats relative to that spender.
4. One seat before and after rotate.
5. Opposite seat to previous spender (offset floor(n/2)).
6. Static rank-owner seat (target - 1) modulo n.
7. Most recently attributable player of predecessor rank target-1, with rotate fallback.
8. Seat having fewest publicly spent ranks above the target, with rotate tie-break.

The evaluation for every triggered third-last champion trace performs exactly one hypothetical simultaneous substitution: owner holding target MUST play target; another seat otherwise intending target spends its smallest own non-target option; all other source champion plays unchanged. Record (i) public candidate accuracy against private rank holdings, (ii) target uniqueness/collision, (iii) immediate count improved or worsened compared with the real source round, (iv) additional future-rank expenditure or savings, (v) whether the champion ultimately won. **These are not counterfactual complete game victories.**

H265's conditional rank uniqueness theorem applies to FIVE/SIX whose hands have 3 cards at the cut; FOUR has 3,3,2,2 and two copies of the rank could occupy both slots of a nonowner, so explicitly audit collisions rather than transferring the theorem.

## Six independent new original-deck cohorts

FOUR **1851400000, 1852400000**, each 250 whole games, champion H262; FIVE **1851500000, 1852500000**, each 350 games, champion H216; SIX **1851600000, 1852600000**, each 350 games, champion H196. All starts are distinct from H265 development starts. Total 1,900 one-card original-deck source games, 100% focused on FOUR/FIVE/SIX. Pair every candidate on the SAME games; do not pool counts across player variants. Source outcomes independently verified using [independent replay](final_round_reservation.py); original 30-card triple multiplicities and public attributable actions asserted.

**Postcollection rule:** this cohort serves for nominator *diagnostics and development*. Do not choose a candidate and call these very same source games fresh holdouts or claim inferred wins. If any candidate offers a plausible reduced-resource-cost option, code a privately executable changed-policy posterior, preregister untouched separate true-game seed blocks, compare complete actual wins with H262/H216/H196, and only promote after favorable independent holdouts. Preserve conditional scarcity/failure examples, skeptical tests and negative findings. No THREE-variant computation this cycle.

[Implementation](h266_public_nominator_census.py) · [skeptical tests](test_h266_public_nominator_census.py).
