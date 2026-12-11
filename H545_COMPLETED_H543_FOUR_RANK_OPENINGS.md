# H545: complete H543 four-rank role-overlay results and H544 independent physical audit

December 11, 2026. This is an **opening-only** result from newly frozen original physical STANDARD FOUR/FIVE/SIX one-card variants, not a full-game victory experiment and not a new champion. Both the [H543 original seven-job source](https://github.com/udeudeude/solving-count-to-10/actions/runs/48897697565) and the [H544 separately implemented physical-replay and tamper audit](https://github.com/udeudeude/solving-count-to-10/actions/runs/48897934477) completed **ALL SEVEN JOBS SUCCESS**. The [original 1,800 individual-deal archive](H544_CAPTURED_H543_ORIGINAL_OPENINGS.json) preserves all 16,200 source binary flags and all six original per-cohort metric dictionaries and counterexamples. H544 reconstructed the original 30-card shuffled decks and all actions separately from H543, verified **2,700 individual flags per cohort** and their exact paired outcomes, and passed deliberately corrupted-flag and provenance tests. No opponent hidden-hand access or postdeal communication.

## Exact restricted theorem

Keep the previously verified collision-safe three-rank public role chart fixed, and test every subset of seats also assigned rank 4. A seat plays its lowest eligible privately held rank 1–4, otherwise a high rank if any, otherwise its lowest held rank. The exact 128-bit integer physical-deal dynamic-programming atlas exhaustively checks all 16/32/64 fourth-rank overlays:

| Variant | Exact maximum probability counting ranks 1–4 in first row | Fourth-rank role mask | Expected rank 1–4 triple extinction | Risk-adjusted mask |
|---|---:|---:|---:|---:|
| FOUR | **13.785100%** | 5 | **0** | 5 |
| FIVE | **11.659055%** | 31 | **4.996%** | 3 |
| SIX | **11.149782%** | 15 | **2.549%** | 7 |

Risk-adjusted means maximize counting-through-four probability minus **one unit for each expected extinct low rank**, not maximize full-game wins. FIVE's risk-adjusted mask 3 has ~10.8229% first-four progress and ~0.0008% expected low-rank triple extinctions; SIX mask 7 has ~10.1355% progress and ~0.6439% expected low-rank triple extinctions. These are exact mathematical probabilities within the chart class. They do not include high-rank fatal extinction from actual filler choices, which is instead measured directly on original physical deals.

## Original actual opening comparison

Six prospectively frozen independent development blocks, 300 **matched original physical deals** per block, 600 per count. Each row used each incumbent qualified champion's actual first-row cards, not an invented simplified baseline.

| Variant | Champion through4 | Pure best through4 | Risk-adjusted through4 | Champion fatal required rank | Pure best fatal | Risk-adjusted fatal |
|---|---:|---:|---:|---:|---:|---:|
| FOUR | **82/600** | 91/600 | 91/600 | 0 | 0 | 0 |
| FIVE | **65/600** | 73/600 | 67/600 | 5 | 21 | 1 |
| SIX | **40/600** | 52/600 | 51/600 | 68 | 22 | **14** |

Exact paired through-four progress, risk-adjusted versus champion: FOUR 84 rescues / 75 regressions, p=.5259 (blocks +11,-2); FIVE 60/58, p=.9267 (blocks -8,+10); SIX 48/37, p=.2780 (blocks +9,+2). **None qualifies as a throughput improvement** under the frozen p<.005/two-positive-block criterion; do not confuse rate differences with evidence of higher eventual victories.

The striking independent result is **SIX's irreversible first-round failure prevention**. Its risk-adjusted fourth-rank chart lowered actual future-needed publicly exhausted rank events from **68/600 to 14/600**, with 68 avoided/14 created on matched deals (exact two-sided p=1.13e-9), positive reductions in both 300-deal cohorts (+28 and +26 prevented events). This is a real and well-supported first-row safety improvement, not a championship result. For FIVE, maximizing raw first-four progress is dangerous: the unrestricted chart increased such failures from 5 to 21, with 5 avoided versus 21 created (p=.002494, harmful).

The exact restricted theorem is borne out by the original physical shuffle tests and independent replay. H544's audit *did not* import H543's selector, simulator, progress scorer or physical-deal routine. Independently reconstructed the public attributable first-row actions from literal seed, hand and predeal chart, reran champion's own genuine first action, and rejected an intentionally flipped archived outcome bit.

## Physical failure and rescue examples

- FOUR original seed **20412041001**: champion's public cards in seat order were (1,10,3,4), stalling at 2. The new chart chose (1,3,4,2), counting through 4 (next target 5).
- FIVE original seed **20412051010**: champion played (1,2,3,4,5), counting through 5 (next target 6). The high-throughput fourth-rank chart played (1,1,8,4,2), immediately colliding twice on rank 1 and staying at 1.
- SIX original seed **20412060018**: champion played (4,2,1,10,5,4), stalling at target 3. The risk-adjusted chart played (4,1,10,2,3,7), counting through rank 4.

These witnesses are individually reconstructed from the original physical archive. They describe only the first simultaneous round.

## Judgment and next research

**No new qualified complete-game champion**: FOUR H384, FIVE H398, SIX H196 remain. No championship holdouts consumed, no THREE optimization. A reduction in first-row public fatality alone is not enough: H521 previously improved SIX opening progress and survival yet lost more complete games, because future simultaneous decisions and posterior likelihoods changed. The next valuable experiment is a **policy-conditioned whole-game continuation of SIX's risk-adjusted opening**, never the unmodified champion's invalid original-policy posterior. In particular, exploit the newfound reduction in mathematically irrecoverable first-row losses without sacrificing coordinated rank 5–10 throughput in the second and third rounds. The historical December 2–8 pilot is judged only on research conducted in that window.

Reproducible sources: [H543 exact atlas](h543_four_rank_tail.cpp), [frozen hypotheses and seed schedule](H543_FROZEN_FOUR_RANK_TAIL.md), [original first-row experiment](h543_four_rank_mask_trial.py), [skeptical tests](test_h543_four_rank_mask.py), [H544 independent physical/tamper auditor](h544_independent_four_rank_audit.py), [H544 skeptical tests](test_h544_independent_four_rank_audit.py), and [all 1,800 original source records](H544_CAPTURED_H543_ORIGINAL_OPENINGS.json).
