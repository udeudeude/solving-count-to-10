# H334: correction of the authentic FOUR STANDARD game horizon

9 December 2026. Rule confirmed by the game's creator in conversation. Original physical 30-card FOUR deal: seat capacities **(8, 8, 7, 7)**; **exactly seven full simultaneous four-player rounds** maximum; each seat contributes one card per round; one card is never played by either long seat. Winning can end play earlier upon counting rank 10. There is **no eighth round** and no two-card round.

## Root-cause analysis and exact witness

Original `game.play` used `while any(hands)` and consequently permitted round eight with only seats 0 and 1. The original `h128_four_true_prior.winner` *explicitly included* an eighth two-seat final payoff after a four-seat seventh round. The physically omniscient FOUR opening ceiling `h134_prefix_ceiling_standard.omniscient_two_rounds` similarly offered two further rounds after the first six, although only one was legal. Other historical scripts contain similar assumptions and may need separate migration.

A concrete original 30-card shuffled deal `deal(4, Random(9))`, with policy `lowest`, is a **loss** after seven full rounds (target 10, unplayed cards 7 and 10). The invalid eighth two-player round would play 7 and 10, count 10 uniquely, and falsely report a **win**. `test_standard_four_five_six.py` and `test_h334_corrected_four_rounds.py` test this witness and the independent game, posterior payoff, and offline feasibility arithmetic.

The conditional H262 public-seat rank-10 mutex at round index five still guarantees *an immediate win when its priority player holds 10*. But **H263's 4933/6000 (82.217%)** complete-game historical report, all former FOUR endgame improvements, and all FOUR two-turn physical opportunity ceilings are **invalid estimates for the actual rules**. Archive them without representing them as corrected-rule evidence. Independent FIVE and SIX game horizons have not changed.

## Frozen FIRST corrected-game development experiment

[Executable audit](h334_seven_round_four_audit.py): corrected `H220CoherentFour` vs corrected `H262CoherentFour`, both using the exact original 8/8/7/7 conditional initial-hand posterior and recalculated single final four-player payoff. Two disjoint original physical development cohorts, **600 each**, starting seeds **2811400000** and **2812400000** (not H262/H263 historical seeds). Independently physically replay *every* complete game; require all four players in each round, seven-round cap, two unused cards after a full loss, and zero use of hidden opponents' cards by live policies. For each contender, record full real wins, matched rescue/regression counts, exact paired test, and witnesses; for defeated strategies, also report when the forbidden two-card eighth turn *would* have manufactured a victory. Historic four-player H263 numbers are neither control arms nor holdouts.

This experiment will describe the new current baseline. No winner promotion on development alone. If H262 appears better than H220 in BOTH development cohorts and the paired exact probability is <0.01, preregister two untouched 3000-game corrected-rule confirmatory cohorts. Otherwise treat both as provisional candidates and design a corrected seven-round opening/terminal strategy rather than automatically selecting a historic one.

## Mandatory continuing audit

1. Update every FOUR-only offline oracle and policy scorer to stop after the seventh full round. Pay special attention to imported `winner` payoff uses, prefix feasible diagnostics, and simulations not using `game.play`.
2. Mark prior FOUR victory rates/holdouts as invalid for legal play; preserve old results with their historic source commits rather than silently overwriting them.
3. Run the standard FOUR/FIVE/SIX rules skeptical tests and new targeted tests before claiming verification. Recompute actual corrected-game complete outcomes; don't transpose original 82% onto the new game.
4. Maintain FIVE H216 and SIX H196 as previously validated pending separate verification; opening-only mathematical FOUR results remain interpretable if they don't include a nonexistent round.

## Research pilot assessment

Finding and correcting a foundational game-definition error is more consequential than a large number of simulation runs. The old seven-day FOUR improvement assessments require re-evaluation against legal rules. This does not retroactively falsify valid first-round theorems, but it withdraws end-to-end winning percentages. Status: source correction committed, fresh H334 audit registered; results not asserted until independent jobs finish.

## H334 first corrected original block: SOURCE-VERIFIED 600 games, not a champion promotion

[Verified first H334 job](https://github.com/udeudeude/solving-count-to-10/actions/runs/48328358444) ran frozen seed start 2811400000, n=600, on the corrected original four-seat seven-round engine with independent physical replay of **every** game. H220 corrected original-posterior **468/600 (78.00%)** actual wins; H262 corrected original-posterior **472/600 (78.67%)**. Paired H262 4 rescues / 0 regressions, exact two-sided p=0.125: **inconclusive**. Among losses at legal seventh-round end, an illegal eighth turn would have invented another **13/600** wins for H220 and **13/600** for H262. H262 source witness first rescue seed2811400074; first ghost win seed2811400007. This does not reuse H263 historical holds. Second disjoint 600 cohort and independent new skeptical CI remained QUEUED at inspection; no pooled result claimed.

---

