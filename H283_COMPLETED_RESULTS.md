# H283 COMPLETED: collision-free full original decks are mathematically universal; timing alone is not

**2026-12-08. Seven GitHub experiment jobs independently passed.** [Passed workflow, including skeptical original-engine verification and six frozen original-deal cohorts](https://github.com/udeudeude/solving-count-to-10/actions/runs/48095906371) · [full source results](H283_RAW_COHORTS.json) · [universal construction and proof](H283_COLLISION_FREE_THEOREM.md).

## 1. Universal mathematical result, not a probability estimate

For every original 4/5/6 player STANDARD physical deal, a constructive regularized bipartite matching algorithm gives a legal *physical* schedule that consumes ALL 30 cards, never plays the same rank twice in one round, and counts 1 in round one. FIVE/SIX use perfect-match decomposition of a regularized d-regular multigraph; FOUR reserves two distinct non1 final cards and decomposes its first seven rounds. A specific real rank1 edge is pinned into the first matching.

These full schedules are generated with hindsight knowledge of ALL hands, so they are **not** permitted decentralized policies. The proof is unconditional across all original deals and does not rely on Monte Carlo. It **does not** guarantee that this collision-free schedule counts all the way to ten, because cards may be exhausted before their target becomes current.

## 2. Six genuine original-deck offline experiments independently verified

Source algorithm preregistered two 1,000-deal blocks per count and exhaustively enumerated permutations of its ONE fixed matching-factorization's round order, leaving the allocation of physical cards to simultaneous rounds unchanged. All outcomes were independently replayed through original game.py and final_round_reservation.independent_replay. **All seven GitHub jobs passed.**

| Players | Fixed arbitrary matching order wins | Best post-deal calendar reorder wins | Block A | Block B |
|---|---:|---:|---:|---:|
| FOUR | 1/2,000 | **736/2,000, 36.80%** | 379/1,000 | 357/1,000 |
| FIVE | 0/2,000 | **998/2,000, 49.90%** | 504/1,000 | 494/1,000 |
| SIX | 0/2,000 | **1,777/2,000, 88.85%** | 885/1,000 | 892/1,000 |

In ALL 6,000 complete original physical deals, the guaranteed construction counted rank1 in the first round, played precisely the original per-seat cards, and never had a rank collision. The post-deal calendar search tried at most 7! / 6! / 5! permutations for FOUR/FIVE/SIX (5,040 / 720 / 120), and stopped at its first successful ordering. The result is for this **one factorization**, not an upper bound on every conceivable schedule.

First pre-registered failed full-calendar seed: FOUR 2026683300; FIVE 2026783300; SIX 2026883300. These are reproducible counterexamples to *this fixed factorization's* success under any round permutation, **not** impossible dealt hands. All original wins and losses are in the raw cohort file with complete representative physical schedules.

## 3. What the result does and does not imply

1. **Proved:** Target collisions are not intrinsically forced by any original physical deal in FOUR/FIVE/SIX, even when every dealt card is eventually played; complete rank1-first collision-free schedules always exist.
2. **Empirically reproduced:** Timing is decisive. SIX's 1,777/2,000 winning reorderings contrast with 0/2,000 for the arbitrary first calendar despite equally perfect rank-uniqueness. FOUR/FIVE show weaker constrained-oracle recovery.
3. **Unproved:** Universally collision-free AND winning schedule, or universal H281 rank-pair timetable. H280's 1,440 sampled physically winnable original deals do not prove either.
4. **Not tested:** Any new no-talk private strategy. These oracle victory counts do not compare a playable challenger to H262/H216/H196, must not be called rescued games, and must not generate a promotion. An actual candidate would have to derive common scheduling from predeal roles, own hands and previous attributable public cards, with correct altered-history Bayesian decisions and fresh independent paired holdouts.

## 4. Seven-day pilot criterion and research handoff

This cycle's useful outcome is a **stronger exact feasibility decomposition**, not work volume. In particular the former local collision-suppression focus can be rejected as a complete explanation of game failure. Prior genuine progress remains FOUR H262's independently positive 6,000-deal source-pinned holdout; FIVE H216 and SIX H196 remain stable, with no newer full-game challenger promotion.

Next substantive direction: prove/disprove existence of a **winning collision-free** omniscient calendar for every deal, perhaps by constrained equitable edge coloring; alternatively use observed 5-round SIX calendar leverage to design a lawful public time-slot strategy, reconstruct changed initial-deal posterior, and evaluate actual original-engine paired games. Avoid using H283's known 6,000 source games as untouched holdouts after this analysis.

Full repository suite was separate from H283's seven passed jobs and must be checked independently. **No THREE computation.** All 6,000 source experiments concerned FOUR/FIVE/SIX STANDARD.
