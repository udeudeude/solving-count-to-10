# H244 frozen protocol: permutation-coded obsolete channels and deadlines

Frozen BEFORE any H244 outcome inspection, 2026-12-07. Primary population is 4, 5 and 6 players in original 30-card STANDARD, exactly one card per active player. Original game.deal uses three of each rank 1..10; FOUR deals 8/8/7/7, FIVE 6 each, SIX 5 each. Public moves remain attributable, simultaneous, and no hidden hands are passed to champion policies. No three-player experiments.

## Exact claim and falsifier
At a common public target t, sender privately possesses two distinct obsolete ranks a<b<t and can play one in round r and the other in round r+1. For either private bit, send low then high (0) or high then low (1), and a receiver decodes by comparing the two publicly attributed rank values, without knowing a,b beforehand. Both are obsolete even if the target increases between rounds. For FIXED other players' two-round actions, every assignment of bits to any number of senders preserves both counting transitions and final physical resource multisets. The sender requires a commitment to complete the second action; early victory, disappearance of a player, a changed receiver policy, or lack of the second card can erase or disrupt it. This is NOT an unconditional safe-strategy or victory theorem.

An odd cycle of private rank-pair supports obstructs H243's one-shot shared coloring, but cannot obstruct this two-round rank-order code. The decoder is global, independent of the private support. Exhaustively check all physically possible target/pair/bit combinations, including the H243 triangle, and all simultaneous bit assignments in audited traces. For contrast, exhibit an exact local counterexample where a receiver reacts to the first rank and the outcomes diverge.

## Deadline hypothesis
H233 found major retrospective opportunities in the THIRD-LAST round (FOUR r=5, FIVE r=3, SIX r=2, zero indexed). A complete two-round bit sent in rounds (r,r+1) can influence that third-last action only when r+1 < the third-last index. In SIX this demands first transmission r=0 when target=1 and NO obsolete rank exists, so it is rigorously impossible for any two-obsolete-card order code to influence SIX's third-last round. FIVE and FOUR may have on-time signals; their prevalence is empirical.

Separately measure codes delivered BEFORE the penultimate round. Quantify number of bits from disjoint two-round windows per sender and number of simultaneous senders possible in one window. Report losses separately from wins, and sample concrete physical witness seeds. These are incumbent observational opportunity counts only, not wins or causal effects.

## Predetermined physical cohorts
Use H220 FOUR, H216 FIVE, H196 SIX unchanged, 2 independent blocks per count:
- FOUR: 1743400000..1743400249 and 1744400000..1744400249 (250 each).
- FIVE: 1743500000..1743500249 and 1744500000..1744500249 (250 each).
- SIX: 1743600000..1743600179 and 1744600000..1744600179 (180 each).

Total 1360 physical games. Independent verification before any interpretation: test_standard_four_five_six, test_h243_zero_error_codebook, test_h244_order_channel. Use Python 3.11, no seed selection after outcome, no hidden information in live champion choices. Record true champion wins as a sanity check only. No challenger, champion promotion, or new actual-win statistic is implied. Save raw complete job output and exact cohort counters. Report BOTH conditional order-code feasibility and decisive lateness.

## Next trial gate
Only after this audit, build a full public-policy-conditioned receiver with explicit erasure handling and a correct likelihood under all altered earlier public actions. Compare on independent paired physical deals by count, followed by untouched holdouts. Do not use the unchanged champion posterior to justify decisions under a changed earlier policy.

Seven-day pilot judged by discoveries, proofs, failed hypotheses, and actual independent game wins, not commit counts or green jobs.
