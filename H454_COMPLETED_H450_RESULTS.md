# H454 completed original H450 source results: scarcity target-switching usually harms, and a charter guard is missing

December 10, 2026. Six independent full 300-game original-deck DEVELOPMENT blocks, 600 games per count, with matched existing qualified champion H384/H398/H196 and both H450 as-implemented arms. This is a completed result of the frozen H450 experiment **as actually coded**, not a new champion or untouched championship confirmation.

[Original seven-job source workflow, every job PASS](https://github.com/udeudeude/solving-count-to-10/actions/runs/48672392781). Literal six `H450_COMPLETE` payloads and each byte of all per-seed winner/changed flags have been preserved in [H453_CAPTURED_H450_ORIGINAL_RECORDS.json](H453_CAPTURED_H450_ORIGINAL_RECORDS.json). The independent [H453 archive and physical replay](https://github.com/udeudeude/solving-count-to-10/actions/runs/48680919149) has **PASSED ALL SEVEN jobs**, including source-byte/arithmetic/deliberate-tamper checks and all six independent complete physical original-game mirror jobs. All original H450 source games were already independently replayed under the game's original full-deal verifier.

## Actual paired winner outcomes

| Count | H384/H398/H196 champion | H450 NOMINEE | Nominee rescue/regress; exact two-sided p | H450 BROADCAST | Broadcast rescue/regress; exact two-sided p |
|---|---:|---:|---|---:|---|
| FOUR | 462/600 | 459/600 | 1/4; .375 | **445/600** | **0/17; .0000152588** |
| FIVE | 321/600 | 319/600 | 0/2; .500 | **306/600** | **0/15; .0000610352** |
| SIX | 139/600 | 141/600 | 3/1; .625 | **135/600** | **6/10; .4544983** |

Individual 300-deal blocks (champion / nominee / broadcast):
- FOUR 20407140000: 237 / 235 / 223; 20407141000: 225 / 224 / 222.
- FIVE 20407150000: 161 / 160 / 153; 20407151000: 160 / 159 / 153.
- SIX 20407160000: 64 / 66 / 67; 20407161000: 75 / 75 / 68.

Every nominee development advancement gate **fails**: FOUR/FIVE lose both blocks, SIX gains in the first and TIES the second, and none meets pooled paired p<.0025. BROADCAST also fails for all three. Do NOT promote any arm or spend untouched 2×3000 champion holdouts. The significantly negative FOUR/FIVE broadcast p values quantify harmful realized paired effects, not improvement.

**Mechanistic clue:** SIX's broadcast rescues six games in its first block yet regresses ten across both blocks, while FOUR/FIVE broadcast never rescues a game. Across FOUR's 21 changed broadcast deals there are only 22 changed seat-actions. At least **16 of FOUR's 17** broadcast regressions therefore occurred with just ONE player's substitution. In FIVE every changed broadcast deal has exactly one changed seat (24 actions in 24 deals), so ALL **15 of 15** broadcast regressions occur with only one responding player. This refutes the simple explanation that damage was mainly from several simultaneously activated volunteers colliding **with each other**. A single unnecessary target injection can interfere with an unchanged champion choice. Nomination greatly lowers the frequency of intervention (FOUR 5 versus 21 changed deals, FIVE 4 versus 24, SIX 5 versus 38); that exposure difference prevents interpreting the nominee/broadcast contrast as a clean causal effect of leader election.

## Serious source/charter discrepancy found by independent code inspection

The **frozen H450 charter** required the incumbent champion action to be an *obsolete* rank and to replace that obsolete action with current target. But the actual `H450Scarcity` callable tests `any(v < target for v in hand)`, not `incumbent < target`. It can therefore replace an **unrelated needed future-rank incumbent** merely because some obsolete card is present in the hand. That broadens the intervention and should not be retroactively described as the precisely frozen obsolete-incumbent treatment. **Crucially, independent H453 physical inspection found ZERO actual future-rank incumbent replacements in all 1,800 H450 deals.** Every one of the 90 broadcast seat substitutions (FOUR 22, FIVE 24, SIX 44) and all 14 nominee substitutions (FOUR 5, FIVE 4, SIX 5) displaced an obsolete rank. Thus the source has a *latent* charter violation, but the empirically observed cohort nonetheless happens to follow the frozen narrower treatment exactly. It would be incorrect to imply that this latent bug caused H450's observed losses; H455 repairs the code for future generalization and independently replicates the treatment. A synthetic test proves the code path is possible: own hand (3,8,9), target 8, incumbent 9, public trigger true returns 8 in H450 whereas the strict charter must return 9.

**H455 immediately corrects this mismatch as a NEW separately frozen experiment**, preserving H450 source, all 1,800 deals and the as-run negative result. [H455 frozen protocol](H455_FROZEN_STRICT_FILLER_REPAIR.md), [new legal source](h455_strict_filler_repair.py), [skeptical tests](test_h455_strict_filler_repair.py), [fresh six-block trial](https://github.com/udeudeude/solving-count-to-10/actions/workflows/h455-strict-filler-repair.yml). Strict nominee is the primary policy; strict broadcast and same-deal old H450 modes are separately labeled diagnostic. H455 is on **six disjoint new 300-game cohorts total, two per count**, not recycled H450 seeds. Its jobs have to finish and its source winner bytes need independent auditing before any claim of success.

## Rules and scientific status

Confirmed independent original 30-card deck, three copies per rank, publicly attributable simultaneous one-card rows, no opponent hidden-hand access by a live policy, no after-deal discussion. FOUR initial hands 8/8/7/7 and exactly seven full rows leaving two cards unused; FIVE six rows; SIX five rows. FOUR changes only final row (not actual future filler conservation), FIVE/SIX only penultimate row. H451's replenishable filler accounting remains an exact identity, not evidence for this particular intervention. The H452 30,000-game independent mathematical-identity census [passed its focused source workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/48672812225).

No THREE optimization, no historical seven-day December 2–8 pilot rescore, no new qualified champion. Existing champions remain FOUR H384, FIVE H398, SIX H196. Legacy broad test workflow is known to fail older FOUR eight-round assumptions; do not report it as passing.

Next: independently archive and analyze H455's strictly charter-consistent fresh outcomes. H453 is fully complete and proves that the latent H450 missing guard was not exercised on these 1,800 original games; compare sample-to-sample effects without claiming an erroneous causal mechanism. Contrast number of changed actions and single-seat regressions, not just named strategy victory totals.