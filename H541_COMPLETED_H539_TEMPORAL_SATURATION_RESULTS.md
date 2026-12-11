# H541: H539 exact private temporal-saturation theorem and 1,800 original full games

December 11, 2026. [**All seven H539 GitHub jobs PASS**](https://github.com/udeudeude/solving-count-to-10/actions/runs/48889394540): skeptical mathematical/physical tests and two fresh independent 300-original-deal full-game cohorts for each STANDARD count FOUR/FIVE/SIX, complete original physical deck, original one-card-per-active-seat protocol, correct FOUR seven complete rounds with TWO unplayed cards. [Original unmodified literal per-seed winner bytes and six entire source job records](H541_CAPTURED_H539_ORIGINAL_FULL_GAMES.json). Independent parsing checks each 0/1 flag, exact per-shard win totals and the **absence of any incumbent-win/challenger-loss pair**. Frozen before trials in [H539 charter](H539_FROZEN_PRIVATE_TEMPORAL_SATURATION.md), [source](h539_private_temporal_saturation.py) and [skeptical tests](test_h539_private_temporal_saturation.py).

## An exact nonregression theorem, stronger than an ordinary certificate

Let R be remaining legal simultaneous rounds including the present one. An acting player knows its own hand and every previously attributed public play. Let S be the distinct needed ranks r at least the current target for which its own remaining copies are **all** unspent physical copies: own_count[r] = 3 - public_spent[r] greater than zero. Since every rank in S can only be counted in a round where this player plays that rank, every possible win requires at least |S| separate rounds from the player. If |S| greater than R, the game is already mathematically lost. If |S| equals R, winning requires using one distinct rank from S **every remaining round**. Thus a champion proposal outside S *certifies that champion's trajectory cannot win* and may be replaced by the smallest S rank without ever converting an actual champion victory into a loss, regardless of later adaptive decisions. This is a **proof**, not an assertion of new wins or a claim of guaranteed immediate progress.

The surprising player-count asymmetry is exact: FIVE/SIX, and FOUR's two seven-card seats, have **exactly R remaining physical cards** at all playable rows. If |S|=R, all R cards must already belong to S, so a legal outside-S proposal is impossible. No FIVE or SIX player can ever satisfy the condition needed to trigger this intervention. FOUR's 8-card players instead have R+1 cards and each leaves one unplayed at the end, creating exactly one potentially dispensable physical card.

## Complete legal original-deck paired results

| Variant | Qualified full-game champion wins | Saturation intervention wins | Games with any changed action | Changed cards | Rescues / regressions |
|---|---:|---:|---:|---:|---:|
| FOUR | **485/600** | 485/600 | 45 | 50 | **0 / 0** |
| FIVE | **316/600** | 316/600 | 0 | 0 | 0 / 0 |
| SIX | **136/600** | 136/600 | 0 | 0 | 0 / 0 |

FOUR's changed cards were only in the **seventh and final legal full round**, never an invented eighth round. All 45 first intervention certificates had R=1. Neither cohort rescued a single actual loss. FIVE/SIX zero triggering is not just empirical: it is independently demonstrated by the hand-capacity argument above.

The best physical counterexample to confusing nonregression with immediate progress is actual FOUR original seed **20411941001**: at the final seventh play, the champion's seat1 chose rank7 and the game ended needing rank8; H539 correctly identified seat1 as the sole remaining owner of rank9 and substituted 9, after which the team finished **still needing rank7**, numerically worse. Both are **losses**. The theorem does not promise monotone target advancement, only protection against turning a formerly possible victory into defeat.

## Status and research implication

This clean negative result demonstrates a mathematically safe protocol that *cannot* help FIVE/SIX, and did not help FOUR in 600 original trials. This is an instructive boundary for future private numerical monopoly proposals. Effort for FIVE/SIX belongs in **coordinating timing and multiperson simultaneous cascades**, not increasing one-seat scheduling obligations. It also establishes that FOUR's two unused cards are a functional part of its information and strategy geometry, not merely a pedantic stopping-rule detail.

No previous virgin champion qualification holdout was used. Qualified incumbents remain FOUR H384, FIVE H398 and SIX H196. No THREE optimization. The historical December 2–8 pilot outcome review remains unchanged.
