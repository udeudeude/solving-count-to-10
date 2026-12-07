# H236 COMPLETE: third-last-round single-seat physical counterfactuals

7 December 2026. **All 7 jobs passed** in the final [skeptical plus six independent original-deck workflows](https://github.com/udeudeude/solving-count-to-10/actions/runs/47894317950). **1,500 physical full-game deals**, 100% FOUR/FIVE/SIX one-card STANDARD. [Frozen-before-outcomes protocol](H236_FROZEN_CRITICAL_EDITS_PROTOCOL.md), [pre-outcome erratum](H236_PREOUTCOME_OUTSIDER_ERRATUM.md), [exact offline source](h236_third_last_critical_edits.py), [skeptic](test_h236_third_last_critical_edits.py). Champions **FOUR H220, FIVE H216, SIX H196 remain unchanged**. No true-win candidate was tested here.

## Independent blocks, including real champion victories

The one-seat-edit column counts games where the champion's third-last joint choice is *physically impossible* to win from, but changing **exactly one** player's choice, leaving all other current moves and all previous rounds fixed, makes the remaining TWO turns omnisciently winnable. This is a retrospective physical oracle, not an achievable private-hand strategy.

| Count | Fresh seed block, n | Champion actual wins | Already extinct BEFORE cut | Alive at cut | Newly fatal rank this turn | One-seat rescue: fatal / nonfatal | Outsider prerequisite rescue |
|---|---|---:|---:|---:|---:|---:|---:|
| FOUR | 1681400000, 300 | 248 | 25 | 187 | 13 | 12 / 13 | 2 |
| FOUR | 1682400000, 300 | 238 | 29 | 192 | 15 | 14 / 16 | 2 |
| FIVE | 1681500000, 300 | 157 | 46 | 249 | 35 | 28 / 18 | 0 |
| FIVE | 1682500000, 300 | 142 | 55 | 239 | 45 | 39 / 20 | 0 |
| SIX | 1681600000, 150 | 26 | 57 | 93 | 37 | 33 / 3 | 12 |
| SIX | 1682600000, 150 | 35 | 49 | 100 | 32 | 28 / 1 | 12 |

All six blocks passed. Distinct, predeclared seed families; final test workflow all success. No three-player computations.

### Pooled results: original champion wins versus omniscient physical ceilings

| STANDARD | Games | Actual champion wins | Exact last-two omniscient oracle | Additional one-seat third-last rescue | Last-two oracle plus one-seat rescue |
|---|---:|---:|---:|---:|---:|
| FOUR H220 | 600 | 486 (81.00%) | 488 (81.33%) | **55 (9.17 percentage points)** | 543 (90.50%) |
| FIVE H216 | 600 | 299 (49.83%) | 376 (62.67%) | **105 (17.50 points)** | 481 (80.17%) |
| SIX H196 | 300 | 61 (20.33%) | 121 (40.33%) | **65 (21.67 points)** | 186 (62.00%) |

These are upper bounds **relative to the frozen public opening and restricted to exactly one third-last actor changing**; they are not general global oracle bounds, not estimates of true win probability, and cannot be used to promote a strategy. Descriptive Wilson 95% intervals on the observed *additional physical rescues per original game*: FOUR 7.11–11.74%, FIVE 14.67–20.74%, SIX 17.38–26.67%. Independence is between physical seeds, not between candidate plans.

### Timing and failure mechanisms

- At the still-live three-round cut, a *newly* extinct necessary rank appeared on the third-last round in FOUR **28/379 (7.39%)**, FIVE **80/488 (16.39%)**, SIX **69/193 (35.75%)**. This independently satisfies the preregistered >=10% prediction for FIVE and SIX, but **falsifies it for FOUR**.
- Such newly fatal choices were physically reversible by one seat in FOUR **26/28**, FIVE **67/80**, SIX **61/69**, assuming omniscient last-two completion. All exceed the exploratory 10% prediction, but the intervention is not privately executable from this offline evidence.
- Among those fatal events, the first/lowest newly dead rank had two or more copies played simultaneously in FOUR **24/28**, FIVE **77/80**, SIX **37/69**. SIX is qualitatively different: **32/69** first fatal ranks ended with a *singleton* last copy on the same turn.
- ONE-seat rescuable cases that **did not** create an immediately extinct rank were FOUR **29**, FIVE **38**, SIX **4**. This isolates a different coordination bottleneck that simple conservation rules miss.

## Counterintuitive theorem correction, established before cohorts were examined

An initial overbroad mathematical claim in the frozen protocol said that a player not discarding a rank could never save the rank if that round exhausts it. **False.** The pre-outcome [erratum](H236_PREOUTCOME_OUTSIDER_ERRATUM.md) preserves the mistake and gives a constructive counterexample. At target 8, the simultaneous choices 9, 7, 10, 6 leave unique last copies of 9 and 10 spent but not counted. The outsider changes 7 to 8. The public unique chain then counts 8, 9, 10 and wins immediately. No physical card is conserved. The condition is **synchronizing the missing predecessor**.

Correct necessary condition: if a newly exhausted required rank appears **at least twice** in the round and remains uncounted, a nonplaying outsider alone cannot rescue it. The duplicate remains nonunique. For an outsider to rescue a just-exhausted necessary rank, that rank must have been played **exactly once** and a revised counting chain must pass it in the same round. This was validated by skeptical synthetic counterexample, exhaustive one-seat enumeration in all eligible original physical games, and the final seven passing jobs.

Actual original-game outsider rescues occurred in FOUR **4/28** newly fatal cases, FIVE **0/80**, SIX **24/69**. This is not an independent gain that can be added to the fatal-rescue count, since culprit and outsider edits can both rescue a particular game. Independent physical witness seeds FOUR **1681400155**, **1682400118**; SIX **1681600003**, **1682600021**. These were discovered on the frozen seed families, not hand-picked as demonstrations.

## Audit and limits

All 30 original physical cards used exactly once, three of each rank 1..10. Source policy sees only own hand, current count, attributable public plays, own seat and pseudorandomness. Simultaneous one-card original rule checked at every active turn, unequal FOUR 8/8/7/7 card schedule respected; independent replay checked the skeptical sample plus periodic failures. Exact omniscient residual evaluator is **only invoked retrospectively after the full game has already been legally played**. All seven final workflow jobs passed; earlier failed development jobs revealed false synthetic tests and the false outsider theorem, which were corrected transparently rather than discarded silently.

A separate deductive caution: **100% of full-game defeats eventually exhaust a necessary rank by definition**, since the source plays until all 30 cards are spent unless it wins. H235's 100% extinction observation is therefore not evidence for any conservation protocol.

## Handoff

A next legitimate **real-win** candidate should exploit the distinction between protecting a rank and **making its last copy count in the current round**. Consider a pre-agreed per-seat precursor-completion responsibility for the current needed target and adjacent forward chain, especially SIX where outsider rescues appeared in both independent blocks. Such conventions must see only private hand and public attributed history, be prospectively frozen, and must rebuild the exact original-deal last-two posterior conditioned on the changed opening before any real-game comparison. Run true paired physical victories separately for FOUR/FIVE/SIX with independent holdouts, not just a more optimistic oracle. Avoid treating H236's ceiling as a champion. Seven-day pilot measured by confirmed actual wins, robust falsified hypotheses and mathematical progress, not the count of successful workflows.
