# H195: Do multi-seat correlated-rank-two codebooks escape H193's exact two-seat trap?

**Exploratory, not proof of global optimality.** Original 30-card physical-deal STANDARD FOUR/FIVE/SIX. Only first-round unique rank-one claimant probability, NOT complete-game victory. Every hypothetical action uses only that seat's own number of ones and twos; no opponents' actual cards.

## Algorithm and reproducibility

Begin with a random complete 8-bit rank-one-claimant codebook for every seat. Cycle through EVERY pair of seats; for each pair, compute its exact unrestricted 256 x 256 joint best-response change given the CURRENT decisions of all other seats, using H193's 11,875,500-weight physical occupancy enumeration and a two-seat bilinear gain objective. Only strictly positive gain moves are accepted. Continue up to four complete sweeps, with deterministic seat and bit tie-breaking. Repeat **40** random initial codebook profiles per count, seeded `195000 + players`. Every accepted change independently checks the complete new weighted singleton mass. This is pair-block coordinate ascent, **not annealing or evolutionary selection**.

| Players | Random restarts | Runs ending at H186 benchmark | Runs ending below H186 | Best exact singleton mass |
| --- | ---: | ---: | ---: | ---: |
| FOUR | 40 | 37 | 3 | 9,090,900 / 11,875,500 |
| FIVE | 40 | 40 | 0 | 8,295,300 / 11,875,500 |
| SIX | 40 | 40 | 0 | 7,488,000 / 11,875,500 |

**No sampled restart improved H186.** The THREE FOUR exceptions show that even powerful full pair-block best responses can become trapped in an inferior, jointly suboptimal codebook. This is empirical optimization evidence only, not exhaustive proof for codebooks across three or more jointly changing seats. The code is intentionally finite and deterministic to ensure fully reproducible negative evidence. A separate partial 200-restart exploratory process completed FOUR and FIVE without beating H186, but ran out of local runtime before producing SIX; these are NOT a uniformly completed three-count experiment and are excluded from the table.

Reproduce: `python h195_pair_block_exploration.py --restarts 40` and `python -m unittest -v test_h195_pair_block_exploration`. Dedicated action verifies on original repository. The H193 theorem is stronger **for every two-seat change around H186**, whereas H195 supplies only a stochastic screen of the substantially larger multi-seat action space.

## Unorthodox ledger

- **H195-A (exploratory evidence against):** multi-seat private-rank-two correlation offers a remote global first-round leader-election basin that systematic pair-block ascent can discover. Zero gains in 120 runs, but not a proof of nonexistence.
- **H195-B (observed):** FOUR possesses worse codebook local equilibria despite exact pair-block optimization. Full multi-player contingencies do have coordination traps.
- **H195-C (next):** optimize complete-game SIX terminal winning probability under correct public history instead of treating rank-one singleton election as an adequate surrogate. H194's new seeded larger replication of historical H133 is already running; note its algorithmic identity openly.

Champions unchanged FOUR H189, FIVE H188, SIX H126; 13 historically confirmed actual-win improvements.

## Independent execution verification

[H195 GitHub source-check and deterministic 40-restart-per-count experiment PASS](https://github.com/udeudeude/solving-count-to-10/actions/runs/47697758157). Three player-count objective invariants independently checked. Exploratory optimization alone still cannot establish global optimality.
