# H237 FROZEN: terminal predecessor synchronization in original STANDARD

7 December 2026. Registered *before* looking at any H237 results.

## Question and deliberately surprising hypothesis

H236 established that simply conserving the final copy of a future rank is not the only way to rescue it. A different player can supply the **missing predecessor in the same simultaneous round**, counting the endangered rank immediately. This raises a counterintuitive test: can sometimes playing the *current* target **instead of** following the champion's optimized Bayesian card choice produce more wins, even though that decision may sacrifice one's usual multi-seat coordination strategy?

H237 tests the narrowest clean **real-win** setting: the **penultimate simultaneous round**. The champions' original-deal Bayesian public posterior remains valid, because **all prior public plays are unchanged**, and after this decision the last remaining cards are compulsory. We explicitly do NOT apply the H236 omniscient oracle to live play and do NOT alter the third-last turn. This is a low-risk terminal-transfer test and NOT a substitute for the larger third-last research opportunity.

## Frozen policy arms (one private, public-only card selection per active player)

The H220 / H216 / H196 champions are literal unchanged controls. Every contender calls its count-specific frozen champion first. At penultimate indexes FOUR=6, FIVE=4, SIX=3, if the actor has two distinct choices, holds the current target, and the baseline did not choose it:

1. `last_target`: play the target if exactly **two** copies of that rank were publicly spent. The actor privately certifies the final physical copy and eliminates target collisions.
2. `scarce_successor`: play the target if the next rank (target + 1, if at most ten) has **two** publicly spent copies. This deliberately anticipates another seat possibly playing the final successor now; no secret knowledge of whether they will is used.
3. `leased_successor`: same scarcity condition, but act only if the actor is the predetermined public claimant seat `(target-1+number_of_previous_rounds) modulo player_count`. A speculative anti-collision control; preagreement occurs before the deal.

All other actions exactly follow champion selection. In particular, four-player short-handed actors with one card cannot change. No discussion after dealing, no hand reveals, all plays attributable and simultaneous, one card per active player, genuine unequal 8/8/7/7 hands for FOUR.

## Registered physical comparisons

Two independent original-shuffled seed families EACH:
- FOUR: 1691400000 and 1692400000; 300 games per family.
- FIVE: 1691500000 and 1692500000; 300 games per family.
- SIX: 1691600000 and 1692600000; 200 games per family.

All four arms use IDENTICAL physical deals and identical random policy seeds within each paired game. Each winning outcome is independently replayed on the first ten cases per cohort plus periodic witnessed divergences. Enforce public active-seat schedule, each physical card, and **exact equality of every contender's public prefix before penultimate**. Report changes and first rescue/regression seed for every arm.

Primary outcome: ***actual original-engine game victories***, separately for FOUR, FIVE, SIX, with discordant-pair exact tests. No pooled cross-count champion. Development gate for *any* one arm: positive wins in both independent cohorts AND two-sided paired p < 0.01/9 = 0.001111 (Bonferroni across 3 modes times 3 counts). Only a survivor receives NEW independent 2x3000 untouched holdouts before championship promotion. If fewer than two discordances, describe the inferential weakness rather than inferring efficacy.

Additional skeptical tests include three mathematically literal triggering cases, private-info noninterference, count-specific cut schedule, one-card physical engine, and source/independent replay. An exact continuation is not presumed superior from H236's omniscient ceiling. H237 tests one cross-disciplinary proposal: **finish a chain now rather than hoard its links**, while retaining a stable pre-established probabilistic plan.

No computation on THREE during this experiment. Negative results and old hypotheses remain visible.
