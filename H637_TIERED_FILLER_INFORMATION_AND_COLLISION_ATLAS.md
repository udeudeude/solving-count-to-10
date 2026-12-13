# H637: role-colored filler information versus fatal rank extinction

**December 13, 2026.** Original physical thirty-card (three of each 1–10) STANDARD only. FOUR 8/8/7/7, exactly seven complete one-card-per-seat rounds; FIVE six rounds; SIX five. No postdeal communication, hidden opponents' cards or reveals. Exact rank-ownership information calculations and 72,000 prospective *first-row-only* original shuffled deals (24,000 each for FOUR/FIVE/SIX). **No true whole-game victory result.**

## Legal predeal role chart

Ranks 1,2,3 are considered in ascending priority; for each, any seat holding at least two copies is permitted to play one, while a singleton holder is permitted only if publicly nominated before dealing. FOUR nominees are rank1 seat2 (short), rank2 seat0, rank3 seats1 and2. FIVE/SIX nominees are rank1 seat0, rank2 seat1, rank3 seats2 and3. Others choose a rank 4..10 by smallest (LOW), largest (HIGH), or predealt even-seat LOW/odd-seat HIGH (ALTERNATING). If none exists, choose largest held 1..3. No private action ever inspects another seat's hand. Every initial physical hand admits a legal one-card action. Filler cannot affect the identity and number of first-row rank1,2,3 plays on ANY physical deal: first-row progress through3 is therefore exactly the same across filler choices.

## Exact marginal original-slot information about surviving future ranks

Exhaust every possible 3-copy-constrained private multiset of size h and weight it by product of C(3,c_r), summing to C(30,h). For future rank r=4..7, compute mutual information between its privately **remaining** count in one seat and its public first action, **conditional on whether that seat played r**; mean across seats and the four ranks. The binary conditioning removes the obvious knowledge from spending rank r. It is marginal information for an external observer, **not** a complete first-row posterior conditioned on an actual player's own hand and all other seats' public moves.

| STANDARD players | LOW bits/rank/seat | ALTERNATING | HIGH |
| --- | ---: | ---: | ---: |
| FOUR | 0.044395 | 0.026336 | 0.019364 |
| FIVE | 0.062522 | 0.048481 | 0.023163 |
| SIX | 0.072752 | 0.049823 | 0.026894 |

Independent unweighted enumeration of all **142,506** five-card subsets of the thirty original physical slots for a SIX seat exactly matches the weighted rank-4 action/remaining-stock table.

## Two separate 12,000-deal physical first-row cohorts per count

Seeds `20643000000`, `20643100000`, plus `100000*players` and position within the cohort. Same physical deck for all three policies. The per-seed binary outcome archives are emitted as literal flags by `h637_original_opening_census.py` with exact paired discordances. 'Extinct' means all three copies of at least one rank 4..10 are spent in the very first row, mathematically making a complete-game victory impossible.

| Players | Future extinction LOW / HIGH / ALTERNATING (of 24,000) | Count through rank 4 LOW / HIGH / ALTERNATING (of 24,000) |
| --- | --- | --- |
| FOUR | 92 / 99 / **0** | 5,295 / 0 / 1,351 |
| FIVE | 1,137 / 1,103 / **141** | 3,986 / 0 / 3,624 |
| SIX | 3,893 / 3,751 / **406** | 2,513 / 5 / **2,898** |

**Counterintuitive SIX finding:** preagreed alternating filler reduces fatal future-rank first-row extinctions by 3,487/24,000 relative to uniform LOW, and **increases** first-row progress through rank4 by 385/24,000. It simultaneously conveys less marginal rank4..7 ownership information than LOW. SIX's apparent Pareto improvement is opening-only and selected from exploratory strategies; only a prospective complete-game trial with **correct charter-conditioned original-deal Bayesian continuation** can establish victory advantage. FOUR is a counterexample to universal extrapolation: alternating filler sharply reduces rank4 progress, 5,295 to 1,351.

Reproducibility: [exact source](h637_tiered_filler_information.py), [paired original first-row source](h637_original_opening_census.py), [independent skeptical tests](test_h637_tiered.py), [workflow](.github/workflows/h637-tiered-filler.yml). The original rank1–3 chart family draws on H352/H353; those prior first-row findings are not claimed as new. Championship holdouts remain untouched, champions FOUR H384/FIVE H398/SIX H196 unchanged, THREE two-card secondary, historical December 2–8 pilot not retroactively rescored.
