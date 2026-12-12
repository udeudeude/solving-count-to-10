# H547: where H543's saved SIX openings actually stop

**Exploratory secondary analysis, December 11, 2026.** This is a post hoc stratification of [H543/H545](H545_COMPLETED_H543_FOUR_RANK_OPENINGS.md) on the exact **1,800 existing matched ORIGINAL physical deals**, *not* 1,800 new games, and emphatically **NOT complete-game winners**. All 16,200 original source metric flags were separately physically reconstructed and tamper-audited by [H544](https://github.com/udeudeude/solving-count-to-10/actions/runs/48897934477). [Reproducible source](h547_first_row_survival_decomposition.py) reads only those archival original source flags; [skeptical independent tests](test_h547_first_row_survival_decomposition.py) assert exact lengths, binary integrity, cohort directions and fixed observed counts.

## Matched first-row facts
Risk-adjusted H543 charter versus its qualified champion, 600 original deals per player count, 300 in each independent cohort:

| STANDARD | Necessary-rank triple exhaustions avoided | Newly introduced | Through-rank-3 paired rescues / regressions | Through-rank-4 rescues / regressions |
|---|---:|---:|---:|---:|
| FOUR | 0 | 0 | 132 / 121 | 84 / 75 |
| FIVE | 5 | 1 | 92 / 114 | 60 / 58 |
| SIX | **68** | **14** | 86 / 67 | 48 / 37 |

Focusing on the **68 SIX original deals where the champion's first row irreversibly exhausts a still-needed rank and the new charter avoids doing so**:
- Only **7/68** charter openings reach rank 3 or beyond (target at least 4).
- Only **2/68** count rank 4 too (target at least 5).
- In **60/68**, **neither** the champion **nor** the safer charter counts through rank 3. Thus the charter's most dramatic protection effect mostly consists of *keeping a previously dead game theoretically alive*, not of suddenly moving the counter far ahead.
- These post-hoc observations reproduce in both independent blocks: saved losses 35 and 33; newly introduced fatal losses 7 and 7; of those protected, only 4 and 3 attain through-3, respectively. Genuine original seed 20412060003 exemplifies this: champion `(through3=0, through4=0, fatal=1)`, safe `(0,0,0)`, all on the **same original shuffled deck**.
- Outside this fatal-prevention stratum, other matched H543 games can still gain or lose opening progress. Do **not** infer complete-game success or causal benefit from these local flags alone.

## Implication and risky new hypothesis
The first-round extinction reduction for SIX is genuine and statistically strong, but **the dominant risk it removes is not an immediate-through-3 success problem**. It is an *option-value* problem: preserving recoverable ranks across subsequent rounds. This pushes the next experiment toward the coherent H546 complete-game posterior trial, rather than rewarding H543 with a champion title for rank safety alone.

**Wild counterhypothesis to test:** Radio-network collision avoidance may increase the number of physically live but strategically uncoordinated games, so the rate of wins *conditional on surviving the opening* can decrease enough to erase the prevention gain. This is not established by H547. H546 was frozen before any subsequent full-game comparison and holds the original-policy champion apart from the changed-policy-conditioned fourth-round plan.

No THREE optimization, no holdout consumption, and no champion change: FOUR H384, FIVE H398, SIX H196.
