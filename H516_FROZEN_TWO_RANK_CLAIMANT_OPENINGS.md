# H516 FROZEN prospective original 4/5/6 two-rank claimant opening study

**Frozen before seeing any H516 source outcomes, December 11, 2026.** This is a new predealt protocol, not a retrofit of H514/H515.

## Origin, falsifiable prediction

H514's 3,000 original shuffled openings show a **throughput inversion**. SIX H513 independent multiplicity-aware contention counts the first rank more often than H196 (542 versus 438 of 1000), but reaches **rank3 or higher** on only 59 versus 235 of 1000. The reason is that maximizing rank1 while every other seat uses a minimum non-one filler causes destructive uncoordinated rank2 contention and fails to schedule multiple ranks together. FOUR and FIVE show analogous but smaller first-rank deficits and much larger throughput deficits. Verified original results: [H514 report](H514_COMPLETED_ORIGINAL_OPENING_RESULTS.md) and [literal archive](H516_CAPTURED_H514_ORIGINAL_OPENINGS.json).

**Unorthodox experiment:** interpret the simultaneously revealed cards as *different frequency channels in a collision network*. Protect rank1 and rank2 in disjoint, publicly predetermined seat coalitions, instead of optimizing rank1 independently. In FIVE/SIX choose rank1 eligible seats 0,1 and rank2 eligible seats 2,3; in FOUR choose rank1 seat0 and rank2 seats1,2. Eligible seats play their rank iff privately held. Everyone else plays a legal rank >=3 if available, otherwise a legally selected own-card fallback. Zero communication after dealing. ONE card per seat. No opponent hands are inspected. An alternate treatment plays the highest rather than the lowest eligible filler >=3, so we can distinguish two-rank claimant benefit from filler-induced collateral exhaustion.

## Frozen comparisons

For EACH count 4/5/6, run TWO newly independent 500-deal original 30-card blocks. FOUR seeds **20409940000**, **20409941000**. FIVE **20409950000**, **20409951000**. SIX **20409960000**, **20409961000**. 3,000 physical first-row games total, not championship holdouts.

Six predetermined opening modes:
1. Actual current qualified H384/H398/H196 champion first row, using genuine own-hand API.
2. H513 independently thinned rank1 attempt with pre-agreed own-multiplicity probabilities and minimum non-one filler.
3. H515 *fixed* coalition rank1 candidate (FOUR seat0, FIVE/SIX seats0+1) and smallest non-one filler.
4. Same H515 claimant subset, largest non-one filler.
5. **NEW** disjoint rank1/rank2 nominee coalitions, selecting lowest own available filler >=3.
6. Same two-rank coalitions, highest own filler >=3.

Reproducible independent simulator random coins for mode2, with no deal seed passed into individual card policies: coins are sampled by the benchmark runner and cannot encode other players' cards. No lookahead, no communication, no full-deal-conditioned choices. For each selected mode record each original deal's exact first-row rank1 counted bit, rank1+rank2 counted bit, rank1+rank2+rank3 counted bit, target after first row, first-row publicly irreparable necessary-rank death, and physical seat-attributed revealed actions for explicit examples. Preserve six blocks of 500 original literal bits and the raw complete H516 results.

**Primary local success criterion:** compared with actual champion, either two-rank claimant mode must improve counting **through rank2** in EACH independent 500-deal block and achieve exact paired two-sided p < 0.005 on pooled 1000. Secondary check: at least no increase in first-row public rank extinction. Even if these tests pass, a **NEW separate coherent full-game policy and prospective original paired games** are required before any new champion qualification. No old policy-conditioned Bayesian posterior may be borrowed after a different opening.

Original game check: FOUR original 8/8/7/7, seven complete rows and two unused, FIVE six rows, SIX five rows. H516 tests only FIRST row. Tests must independently replay each mode's opening through the physical `game.play` scorer and reject illegal actions or unexpected seed ranges. THREE variant untouched. Seven-day pilot assessed on actual complete-game qualified victories, not local progress.
