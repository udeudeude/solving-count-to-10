# H287 independently completed: exact all-round rainbow theorem and OFFLINE 6,000-deal negative ablation

**December 8, 2026.** [Exact constructive theorem](H287_RAINBOW_ALL_ROUNDS_THEOREM.md) ·
[reproducible complete cohorts](H287_RAW_COHORTS.json) · [source](h287_ablation.py) ·
[all SEVEN original-engine jobs PASSED](https://github.com/udeudeude/solving-count-to-10/actions/runs/48129465739).

## Mathematical result: PROVED

Every legal original FOUR/FIVE/SIX 30-card STANDARD deal in which ranks 1 and 2 are not **both entirely concentrated in one hand** has a complete 30-card **zero-in-round-rank-collision** schedule that counts rank 1 and rank 2 already in **round one**. This holds for ALL SIX deals because no five-card hand can contain six low cards. FOUR/FIVE have rare exact obstructions. The proof combines a low-card Hall matching with remaining-card bipartite edge coloring; FOUR's two long hands are handled through a reserved distinct-rank eighth round. This is physical possibility with forbidden perfect knowledge, not a legal distributed team policy.

Five independent skeptical tests passed with actual original game.py, alternative brute-force opening-feasibility checker, all holder anchor pairs over 1,050 sampled real deals, 1,500 complete original game physical replays, rank conservation and exact FOUR unequal-hand auditing.

## Offline paired original-deck ablation (NOT champion trials)

Two independently seeded **1,000-deal** blocks for each player count, 6,000 matched original full games, all six jobs passed and reproduced the locally observed complete physical outcomes exactly. One hindsight calendar forces only rank 1 in its first collision-free row; the other forces both ranks 1 and 2. Both use the same deterministic residual edge-coloring routine but can appoint different first-rank seats. The single-anchor calendar already counted both ranks first round on almost every sampled deal, so this is **not an experiment isolating the effect of playing 2 early**.

| Players | One-anchor wins / 2000 | Two-anchor wins / 2000 | Two-anchor rescues / regressions | Exact paired two-sided p |
|---|---:|---:|---:|---:|
| FOUR | 349 | 276 | 87 / 160 | 0.0000039664 |
| FIVE | 1178 | 1164 | 298 / 312 | 0.59868 |
| SIX | 1723 | 1656 | 155 / 222 | 0.00065635 |

In these samples, the one-anchor calendar counted both 1 and 2 immediately FOUR 1,980/2,000, FIVE 1,992/2,000, SIX 1,998/2,000; the paired-anchor calendar did so in 2,000/2,000 for all three (no concentration obstructions occurred). **Fewer complete-game wins despite never less first-round progress** occurred in FOUR and SIX under this exact fixed deterministic factorization. This is a robust NEGATIVE result about choosing physical global calendars, not a causal result about target order in all schedules, nor a contradiction of the existence theorem.

Representative paired source-deal witnesses, verifiable by rerunning the entire frozen physical calendar:
- FOUR rescue 2030876124; regression 2030876160.
- FIVE rescue 2031876109; regression 2031876103.
- SIX rescue 2032876113; regression 2032876111.

The original game stops on reaching 11 and otherwise plays one per active seat. The offline complete calendar is valid for **all 30 original cards**, even if an actual winning game terminates before every card is played. No player is permitted to know these omniscient choices live.

### Scientific disposition

- **Proof:** all-count conditional universal existence of first-round 1+2 and zero rank collisions throughout.
- **Finite independent confirmation:** 7/7 GitHub jobs, including original-engine replays and six source-frozen physical paired cohorts.
- **Empirical but NONPLAYABLE:** 6,000 matched deterministic oracle comparisons, with a clear negative for FOUR and SIX.
- **Open:** a privately executable strategy improving actual team victories. No legal 4/5/6 challenger was compared with the champions in H287; no holdout and no promotion. FOUR H262, FIVE H216, SIX H196 remain frozen.

**Research direction:** Use H286 first-round private-information obstruction alongside H287's guaranteed physical schedules to invent and test a legal public-history-based temporal coordination method. Do not infer an actual-game victory gain from theorems or collision counts alone. Next real-game evaluation must separately compare each player count against its champion, reconstruct changed-policy physical posterior, inspect failures and protect independent holdouts.

Seven-day pilot remains objectively anchored by H262's independently replicated FOUR +35/6000 real wins, not by H287's nonplayable oracle. No THREE two-card research in this cycle.
