# H622: all five original SIX routed-policy discordances reconstructed

December 13, 2026. [Original complete 300-game physical replay job PASSED](https://github.com/udeudeude/solving-count-to-10/actions/runs/49082699167); original paired data from the independently verified [H620](H620_CAPTURED_ORIGINAL_SIX.json). Literal full original hands and public rows, all five witness cases: [archive](H622_CAPTURED_ORIGINAL_FIVE_DISCORDANCES.json). **This is an outcome-selected retrospective investigation of the same 300 H620 development games, not a new winning-strategy trial.**

H196 won 66/300, H620 router 63/300. Exactly **one rescue and four regressions**, two-sided exact paired p=.375. All five first deviated in round 4 of SIX's at-most-five-round game, and each uses only preagreed public routing plus individual private hands.

| Original deal seed | Champion vs router | First divergent current target | Immediate champion → router target | Previously needed rank extinction (champion → router) |
| --- | --- | --- | --- | --- |
| 20620060040 | WIN → LOSE | 5 | 11 → 5 | none → 5,6,8 |
| 20620060054 | WIN → LOSE | 6 | 8 → 6 | none → 6,7 |
| 20620060098 | WIN → LOSE | 7 | 9 → 7 | none → 7 |
| 20620060124 | LOSE → WIN | 7 | 7 → 11 | 8 → none |
| 20620160102 | WIN → LOSE | 5 | 7 → 6 | none → 8 |

Thus all **four** regressions reduced immediate progress and newly exhausted at least one still-needed rank at the first divergent row, whereas the sole rescue immediately completed the count and avoided an extinct rank. **Irrecoverability theorem for each of the four actual cases:** once all three physical copies of a rank `v >= current target` have appeared publicly, no later legal play can count through `v`. Each routed regression therefore became mathematically impossible to win **at its first divergent row**, regardless of how perfectly all players could act afterward. This is a definitive physical conservation argument, stronger than association between slow progress and loss. It remains a selected-sample result and says nothing about how often a different legal prospective strategy can avoid these failures. The first three regressions introduced a duplicate current target; the last was a two-seat swap that sacrificed target6's unique appearance. Exact original-card causes and adaptive downstream histories are in the archive. These selected examples do not establish general win-rate effects or justify a new policy.

The initial skeptical test failed because its artificial prefix had **five copies** of ranks4 and5, contradicting the original physical deck; the production replayer PASSED. [Corrected fixture](https://github.com/udeudeude/solving-count-to-10/commit/10687ea39e302fdd40b45aa802c1fa788221088e) now enforces physical copies and tests the same mathematical property. Independent rerun was queued at report preparation. Distinguish successful original replay from a not-yet-verified corrected skeptical check.

Next genuinely prospective focus is H623's earlier obsolete-card information channel. The strategy posterior must be reconditioned before any live altered-play comparison.
