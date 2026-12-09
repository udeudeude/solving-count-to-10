# H352: exact three-rank nominee interference and physical opening frontier

**New mathematical calculation, 9 December 2026, registered before any H352 original shuffled-deal validation.** [Executable integer original-physical enumeration](h352_three_rank_exact.py) · [independent skeptical physics/engine checks](test_h352_three_rank_exact.py) · [six frozen original 5,000-deal paired first-row trials](h352_first_three_rank_opening_census.py). The calculation gives an optimum **only in its precisely specified opening charter**, not an optimal game strategy or end-to-end success claim.

## Fully playable private/public first-card rule

For each original FOUR/FIVE/SIX deal with hand capacities **8/8/7/7, 6 each, or 5 each**, agree before dealing that seat 0 is rank-one nominee and seat 1 is rank-two nominee. A player holding at least **two** copies of a rank has a *private numerical monopoly certificate* and may claim that rank regardless of nomination. Each seat prioritizes ranks **1, then 2, then 3**, taking a lower rank if holding its certificate or being publicly nominated for that rank. Rank three gets either one or two preagreed singleton nominees. If none applies, play the smallest physically held rank **4 or higher**.

This fallback is **always possible** whenever no rank 1/2/3 claim is authorized: a FIVE-card or larger original hand consisting entirely of ranks 1/2/3 necessarily has a duplicate by the pigeonhole principle; that duplicate is eligible by certificate. The same applies to larger FOUR/FIVE hands. No opponent's hidden cards are read, each active seat plays exactly one original held card, and rank1/2/3 can **never** be played three times on the opening reveal in this particular charter. These are direct private-hand proofs, independent of chance.

## Exact complete ORIGINAL physical rank-one, -two and -three placement space

Choose the three physical rank-one slots from 30, the three rank-two slots from the remaining 27, then the three rank-three slots from the remaining 24. Therefore the full equally likely sample space has

`C(30,3) C(27,3) C(24,3) = 24,036,012,000`

physical arrangements, **not 30-card random simulation**. For initial seat capacity `K_i`, a particular occupancy triple `a_i,b_i,c_i` has integer weight

`product_i C(K_i,a_i) C(K_i-a_i,b_i) C(K_i-a_i-b_i,c_i)`,

and that weight sums to the exact denominator for each of the three player counts. Count how many seats actually choose each rank under the private rule, and declare success only when exactly one player chooses each of 1, 2 and 3 in the **same first reveal**. All remaining original rank4..10 cards are safe high fillers, irrespective of their own values.

With rank1 seat0 and rank2 seat1 frozen, exhaustive search considers **each possible 1-seat or 2-seat rank3 nomination set**:

| Players | Best one rank3 nominee | P(count 1..3 first row) | Best two nominees | P(count 1..3) | P(double rank3), one -> two |
| --- | --- | ---: | --- | ---: | ---: |
| FOUR | seat 2 (tie seat3) | **7,467,503,568/24,036,012,000 = 31.068%** | seats 0,2 (tie 0,3) | **7,939,460,816/... = 33.032%** | **4.978% -> 11.969%** |
| FIVE | seat2 (tie 3,4) | **6,257,844,480/... = 26.035%** | seats2,3 (tie 2,4 and3,4) | **6,612,432,240/... = 27.511%** | **5.414% -> 22.074%** |
| SIX | seat2 (tie3,4,5) | **4,937,763,000/... = 20.543%** | seats2,3 (ties among 2..5) | **5,436,184,000/... = 22.617%** | **4.634% -> 19.272%** |

An extra rank-three singleton nominee adds only **1.964, 1.475, 2.074 percentage points** of immediate three-rank success for FOUR/FIVE/SIX, respectively, but increases double-rank-three expenditure by **6.991, 16.659, 14.638 points**. Compare H350: an analogous second rank-two nominee *reduced* the joint first-two-rank success in FOUR and FIVE. Thus the sign of adding a nominee depends on which rank and pre-existing earlier seat obligations: an exact **rank-dependent nominee interference** result, not an all-purpose rule that two nominees are better or worse.

Even among SINGLE rank3 nominees, putting seat1 in charge of rank3 (already nominated for rank2) yields only **21.612%, 19.615%, 15.336%** chain-through-three success for FOUR/FIVE/SIX. Separate seat2 raises it to **31.068%, 26.035%, 20.543%**. This is a substantial one-card-per-seat self-interference effect; the optimal rank3 nominee should not merely be copied from rank2 in this restricted class. Four-seat hand-size asymmetry is explicitly weighted.

**Independent arithmetic cross-check against H350:** summing out rank3 exactly recovers H350 single-rank2-nominee two-rank success numerators: FOUR `6,285,300`, FIVE `5,353,640`, SIX `4,449,000`, each under H350 denominator 11,875,500. Since `24,036,012,000/11,875,500=2024`, the H352 first-two-rank weighted counts are exactly `2024` times these numbers. This exact reduction is a strong consistency check against the already independently replicated H350 physical census.

## Precommitted physical first-reveal independent validation

Six new disjoint 5,000-original-physical-deal source runs, two blocks per player count:

- FOUR: 14162000000 and 14163000000.
- FIVE: 14172000000 and 14173000000.
- SIX: 14182000000 and 14183000000.

Every arm sees the **same** original shuffled physical deck, each initial move sees only its own hand, and public seat attribution is independently replayed. Compare **current legal-game champion's actual initial choices**, best one-rank3 nominee, best two-rank3 nominees, and the intentionally collocated (rank3 seat1) ablation. Report actual rank1/2/3 unique, double, triple and the count-through-rank3 event. Record exact paired rescue/regression *of the first-round chain*, never confuse these with entire-game rescue/regression. The exact charter-class percentages above are established mathematical expectations; the source-shuffle cohort is an independent implementation/conventional first-row champion comparison.

**Falsifier and sequel:** if the direct physical shuffle has an incompatible first-three frequency, inspect and fix the exact slot or first_card logic. Only if a three-rank modification looks promising against real champion openings design new *true physical-original-conditioned* FOUR/FIVE/SIX Bayesian later-round continuations and test actual complete legal wins. Do **not** graft H262, H216, or H196's old posterior unchanged onto a different opening. No THREE work and no championship holdout consumption.
