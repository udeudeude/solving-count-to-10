# H256 prospective protocol: coordinated last-rank anticollision

**Frozen before examining any H256 game outcome.** Date 2026-12-07. Only FOUR, FIVE, SIX STANDARD with one card per active player, complete original 30-card three-copy ranks, unequal FOUR 8/8/7/7. Three-player two-distinct-card mode excluded.

## Hypothesis and mathematical claim

At the **penultimate** decision only (zero-index FOUR round 6, FIVE round 4, SIX round 3), and **only if public target is 10 and no 10 has appeared**, all three rank-10 copies remain. Each player's final turn is compulsory, so the new public prefix cannot cause an invalid later Bayesian decision. A publicly agreed pre-deal uniform subset creates negatively correlated rank-10 claims. Let players with two 10s play one now; one-card holders of 10 must play it. For optional hands with exactly one 10, play it now only if in the public subset; otherwise use the other card. All other decisions retain the frozen H220/H216/H196 champion. The subset is sampled independently of the original deal and is visible to all players **before dealing**, with no postdeal discussion.

FOUR: choose zero optional seats. Among residual hand capacities (2,2,1,1), a distribution of three 10s ensures exactly one or two 10s are played now; the team therefore counts 10 immediately or has exactly one surviving 10 compulsorily played in its final round. **Pointwise victory theorem** for this very narrow trigger, not a solved game or proof that the trigger occurs frequently.

FIVE: publicly choose exactly two seats from five. SIX: publicly choose exactly three from six. In either configuration, exhaustive enumeration over every possible allocation of three 10s across penultimate two-card hands guarantees a **90% or greater probability of victory over the independent public lottery**. A 2+1 distribution wins with certainty; three singleton holders give exactly 90%. This is a worst-case conditional probability over the independent public draw, NOT over physical deals and NOT a guarantee for a fixed chosen subset. Two-card ordinary private independent coins limited to 75% on three singleton holders at best; correlated seat selection gives 90%. A strategy may still lose games the incumbent would win, especially FIVE/SIX. FOUR pointwise nonregression is an actual theorem under the trigger.

## Experiment: independent paired complete games

Prespecified cohorts: FOUR 2x600 original deals with first seeds 1771400000 / 1772400000; FIVE 2x500 at 1771500000 / 1772500000; SIX 2x500 at 1771600000 / 1772600000. Distinct family, no retrospective selection. Control and contender receive the *same* original deal and policy random stream. The public lottery is separately generated with seed `deal_seed + 8000000000`; this is a reproducible simulation of a pre-deal draw and never available as a private-hand feature. Preserve baseline and challenger traces and independently replay every game and every attributed single-card action.

Primary: actual victory difference by player count with paired rescue/regression sign-test; independent block direction. Secondary: incidence of precise target-10/three-copy trigger, conditional wins, changed traces, physical witnesses. **Promotion gate:** both independent cohorts favorable, pooled two-sided exact paired p<0.01, then independently frozen untouched 2x3000 holdout confirming a positive effect with p<0.01. No new champion before that. A four-player theorem of conditional nonregression does not itself establish a significant global improvement.

Skeptical tests: independently enumerate all private rank-10 distributions and all public subsets; assert FOUR 100% and FIVE/SIX minimum 90%; verify THREE remaining 10s using public plays; original engine’s 30-card/active seat/one-card/unequal-hand invariants; unaffected prefixes; unchanged policies outside the frozen trigger; full original independent replay. Distinguish mathematical conditional certainty, empirical seed-dependent effects, and actual victories.

## Failure risks and transfer

Even though FIVE/SIX improve the minimax last-rank *conditional* success rate, a private baseline may exploit correlated posterior and already win more than 90% in reached states. Moreover, a rare trigger can make a theorem strategically insignificant. There must be no claims of average win gains before the paired original experiments finish. If the data are negative or triggerless, retain that falsification and investigate coordinated **earlier-round** predecessor supply rather than retuning these same seeds. No three-player computation.
