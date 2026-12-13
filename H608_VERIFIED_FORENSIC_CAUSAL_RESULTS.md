# H608 source-verified forensic closure: future-card swaps dominate singleton-delay damage

**December 12, 2026 (Eastern); retrospective analysis of H607's already frozen 360 original physical development deals.** [Preregistration](H608_FROZEN_H607_INTERVENTION_FORENSICS.md) · [audited code](h608_tempo_change_forensics.py) · [skeptical tests](test_h608_tempo_change_forensics.py) · [all 4 GitHub jobs passed](https://github.com/udeudeude/solving-count-to-10/actions/runs/49061444685) · [every 81 physical intervention record](H608_CAPTURED_VERIFIED_INTERVENTION_FORENSICS.json). No new sampled deals, strategy or independent cohort was used here.

## Complete original intervention census

The source recomputed EVERY H607 champion, spend and reserve trajectory on the exact preregistered original deals, compared original winner flags and independently replayed every physical full game (1,080 replays). Of the 81 penultimate interventions, FOUR 15 were reserve and none spend, FIVE 39 reserve and eight spend, SIX 19 reserve and none spend.

| STANDARD variant / protocol | Total actual changes | Other card obsolete | Other card future | Rescues | Regressions |
|---|---:|---:|---:|---:|---:|
| FOUR reserve | 15 | 9 | 6 | 0 | 3 (1 obsolete, 2 future) |
| FIVE reserve | 39 | 2 | 37 | 1 (future) | 19 (2 obsolete, 17 future) |
| FIVE spend | 8 | 6 | 2 | 0 | 2 (both future) |
| SIX reserve | 19 | 2 | 17 | 0 | 3 (all future) |
| **All** | **81** | **19** | **62** | **1** | **27** |

The unmodified physical champion remains the comparator in every row. **FIVE's 17 future-card reserve regressions account for 17 of its 19 losses.** This supports the empirical causal diagnosis that the *particular* rule of postponing a publicly unique current target in favor of a future rank frequently sacrifices required early progression. It does NOT mean that every future substitution is harmful, nor that obsolete deferrals are universally safe. The single FIVE rescue used a future card.

Among 19 obsolete-card interventions in the source, there were **zero rescues and three regressions**; among 62 future-card interventions, **one rescue and 24 regressions**. These are highly selected within-deal causal counterfactuals under the registered policy, **not** independent trials or population intervention odds.

## Explicit opposite-sign original FIVE witnesses

- Original FIVE seed **20607050014**, public target 7. The champion played penultimate row **(10,3,8,7,6)** and advanced to 9, then its compulsory final row **(8,6,9,10,10)** lost. The reserve protocol replaced seat 3's 7 with future 10: penultimate row **(10,3,8,10,6)** retained target 7, then compulsory final **(8,6,9,7,10)** advanced to victory. This establishes a real, legally reproducible exception to any blanket 'always spend a singleton now' conjecture.
- Original FIVE seed **20607050023**, also target 7. The champion played seat 2's future 10 in row **(10,8,10,5,6)**, leaving target 7, then its last row **(4,9,7,8,10)** won. The *spend-now* protocol instead played seat 2's 7 in **(10,8,7,5,6)**, immediately advanced target to 9, but the final **(4,9,10,8,10)** lost. Both strategies used only legal private-hands/public-history play. This is a concrete conflict between maximizing immediate progress and preserving future rank 10, consistent with prior H507 warning.

For FIVE and SIX, exact offline compulsory last-row enumeration independently matched the actual strategy outcome for every substitution. FOUR's two long-hand players retain a choice in the seventh round; their posterior plans were recomputed under the altered opening, so fixed-final-row extrapolations or H509's assumptions cannot simply be applied unchanged.

## Error correction and skeptical status

The original H608 four-job audit at [run 49056027318](https://github.com/udeudeude/solving-count-to-10/actions/runs/49056027318) failed at the **last archive consistency assertion** because empty mode counts omitted the key `interventions` for FOUR/SIX's zero-change 'spend' arms. No physical replay or core forensics assertion failed. Fixed the zero-count lookup at [commit 1e528741](https://github.com/udeudeude/solving-count-to-10/commit/1e528741e61a128199ae0526ec478783fb9a331a), without modifying eligibility, policy, seed, win oracle, or stored H607 outcomes. Re-run [49061444685](https://github.com/udeudeude/solving-count-to-10/actions/runs/49061444685) passed **FOUR, FIVE, SIX and independent skeptics, 4/4**; all 81 per-seed intervention records were captured and re-checked against independent outcome arithmetic.

## Scientific interpretation and next

H608 diagnoses H607's failure, it does not validate an improved protocol. A potentially better legal multi-seat direction is explicit **collision avoidance when TWO current-target cards remain** rather than hoarding a mathematically certified monopoly. H609 preregisters a deterministic public-parity target-allocation turnstile, subject to independent skeptical tests and two fresh matched 60-deal development blocks per each of FOUR/FIVE/SIX. The risk of silencing all eligible owners is registered in advance; no outcome should be claimed before the source jobs complete.

Qualified legal champions remain **FOUR H384, FIVE H398 and SIX H196**; championship holdouts untouched; THREE two-card secondary; original December 2-8 seven-day pilot unaltered.
