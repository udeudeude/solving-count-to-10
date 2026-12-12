# H568: full-game open-hand rainbow wins on three adversarial FOUR/FIVE families

**December 11, 2026.** This is an independent *unrestricted* full-game check after H566/H567 proved that otherwise perfect rank-pair-balanced schedules can fail on perfectly playable deals. The prior theorems gave mathematical counterexamples to restricted templates, not to Hunter's actual game. H568 asks a different, crucial question: **does an unconstrained, collision-free, correctly ordered winning schedule still exist on entire families of such hostile ownership patterns?**

## Reproducible study and physical legality

The [source](h568_adversarial_full_game_rainbow.py) generates **400 distinct original-deck physical deals for each family**, then invokes the already separate [H563 complete open-hand mixed-integer scheduler](h563_exact_open_hands.py) with genuine 7/6-round limits, **no adjacent-pair quotas**, and no duplicate rank in any round. Every returned winner is replayed using the original [one-card game engine](game.py) with all relevant original hand capacities. A solver timeout is NOT an impossibility certificate; no hidden hands are passed to legal playing policies because these are retrospective all-hands mathematical oracles.

| Adversarial family | Mandatory concentration and exact hand sizes | Local original deals | Independently replayed unrestricted rainbow wins |
|---|---|---:|---:|
| FOUR double seam | Seat 0 owns all 2s and 3s; seat 1 owns all 6s and 7s. Remaining 18 cards assigned to produce 8/8/7/7. | 400 | **400** |
| FIVE stranded seat | Seat 0 exactly `111444`; remaining 24 physical cards assigned to four other six-card hands. | 400 | **400** |
| FIVE global two-seat trap | Seat 0 exactly `444888`, seat 1 exactly `333999`; remaining 18 cards assigned to three other six-card hands. | 400 | **400** |

All three families contain valid original physical deals satisfying the extreme structural preconditions. The FOUR family enforces two disjoint cross-pair monopoly seams; in FIVE, the first family leaves a six-card seat unable to act in staircase row 2, while the second family admits a multirow rank-copy overuse obstruction under staircase pair quotas. By H566/H567, **none** of these 1,200 deals can win under the corresponding fixed adjacent-pair-balanced schedule. But they can win the unrestricted actual game with full hands revealed.

### Reproduction

[Exact study script](h568_adversarial_full_game_rainbow.py) · [Independent skeptical generator and actual-game checks](test_h568_adversarial_full_game_rainbow.py) · [four-job GitHub physical verification workflow](https://github.com/udeudeude/solving-count-to-10/actions/workflows/h568-adversarial-rainbow.yml).

Run from the repository root after installing SciPy and NumPy:

```sh
python h568_adversarial_full_game_rainbow.py --family four_two_seam --games 400
python h568_adversarial_full_game_rainbow.py --family five_stranded --games 400
python h568_adversarial_full_game_rainbow.py --family five_global --games 400
python -m unittest -v test_h568_adversarial_full_game_rainbow
```

For the first two families, generation uses a sequential Python `Random(20601270)` stream, advancing it through 400 FOUR deals before the FIVE stranded-seat cohort; the global two-seat cohort uses independent `Random(20601271)`. Each original physical deal is sampled by shuffling only the still-unassigned physical cards and distributing them into the required seats. These are adversarial **conditional** samples, not uniformly sampled unrestricted original deals, and never consume championship holdouts.

## Interpretation

**Empirical finding, not proof:** All 1,200 deliberately hostile initial deals in these development cohorts admit unrestricted, collision-free seven/six-row wins. The local exact solver returned an actual winning certificate for every one, and a separately implemented physical replay confirmed it. The [H566 FIVE](H566_FIVE_PAIR_STAIRCASE_STRESS_TEST.md) and [H567 FOUR](H567_FOUR_GHOST_PAIR_FACTORIZATION_AND_SEAM_OBSTRUCTION.md) impossibilities are therefore decisively **template failures**, not evidence of any impossible original FULL game deal.

**Proved before the samples:** All FOUR and FIVE deals admit complete collision-free *unordered* rows, even with strong rank-pair quotas, but chronology is the missing ingredient. Fixed pair quotas can force too many strict rank-time separations or deplete rank copies on the wrong rows.

**Still open:** Whether EVERY original FOUR and FIVE deal is winnable unrestricted with cheating, and which policies attain higher legal private-hand victory rates. No universally winning hidden-hand strategy has been derived, no legal champion H384/H398/H196 changed, no THREE optimization occurred, and no untouched championship holdouts were used.

The independent H568 workflow was queued at the initial report checkpoint; the reported 1,200 favorable outcomes were locally obtained using a separate SciPy model and are to be independently reproduced by the committed H563-based workflow. Do not report that remote verification completed before checking its final status.

**Next experiment:** Search for a structural global obstruction that survives *unrestricted* rank assignment and chronological card conservation, rather than optimizing adversarial arrangements only against a restrictive, elegant mathematical schedule. In parallel, explore adaptive consecutive-rank groupings and monotone path/edge-coloring conditions that might turn the universal unordered-row theorem into an actual FOUR/FIVE universal-winning theorem.
