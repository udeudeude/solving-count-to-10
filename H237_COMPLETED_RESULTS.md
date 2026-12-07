# H237 COMPLETE: terminal predecessor interventions, actual-game negative trial

7 December 2026. The prospective [frozen protocol](H237_FROZEN_TERMINAL_PREDECESSOR_PROTOCOL.md), original one-card source, and two independently seeded cohorts per count were executed unchanged after GitHub runner startup recovered. [All seven GitHub jobs passed](https://github.com/udeudeude/solving-count-to-10/actions/runs/47910897606). Original 30-card full games: FOUR 600, FIVE 600, SIX 400, total **1,600 physically paired deals**; all baseline and candidate decisions were checked against original simultaneous attributed active seats, with independent replay on prespecified and divergent cases. No three-player computation.

## True paired wins, by count

| Count (games) | Frozen actual-win champion | Last-target copy override | Scarce-successor override | Leased scarce-successor override |
|---|---:|---:|---:|---:|
| FOUR (600) | H220 **478** | 478 | 457 | 471 |
| FIVE (600) | H216 **302** | 300 | 239 | 278 |
| SIX (400) | H196 **97** | 98 | 79 | 93 |

The counts are complete real wins, not retrospective physical opportunity scores. Arms were evaluated on identical original deals, random policy seeds, and unchanged public prefixes before the penultimate turn.

Matched rescues/regressions (relative to each count's champion), with exact two-sided discordant-pair probability:

| Count | Last target | Scarce successor | Leased successor |
|---|---|---|---|
| FOUR | 0 / 0 (p=1) | **0 / 21 (p=9.54×10⁻⁷)** | 0 / 7 (p=.015625) |
| FIVE | 1 / 3 (p=.625) | **0 / 63 (p=2.17×10⁻¹⁹)** | **1 / 25 (p≈8.05×10⁻⁷)** |
| SIX | 1 / 0 (p=1) | **0 / 18 (p≈7.63×10⁻⁶)** | 2 / 6 (p≈.289) |

Independent block-level reference victories: FOUR 240 and 238; FIVE 141 and 161; SIX 48 and 49. SIX last-target's only rescue occurred in the first block (seed 1691600002); the second had zero. The original development promotion criterion was positive BOTH cohorts plus corrected p<.001111 across nine count/mode comparisons, followed by new 2x3000 holdouts. **No mode met it**. In fact, automatic predecessor completion based only on successor scarcity is strongly, consistently harmful at all counts.

Real witnessed regressions: FOUR 1691400049; FIVE 1691500001; SIX 1691600051 for scarce-successor. All complete original game traces independently replayed where changed. There was no clandestine knowledge of other hands in the live policy: [h237_terminal_predecessor.py](h237_terminal_predecessor.py) sees own cards, the public trace, and seat identifier only.

## Judgment and handoff

The hindsight H236 missing-predecessor opportunity does **not** justify indiscriminately forcing the predecessor at the penultimate turn: well-coordinated contingent champion choices were broken. Preserve this negative result and avoid another small terminal forcing-rule sweep. H238/H239's narrower safety certificates and H240's prior-round information argument are the meaningful next discriminators. Champion registry remains FOUR H220, FIVE H216, SIX H196.
