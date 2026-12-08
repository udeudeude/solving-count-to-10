# H252 complete: resource-neutral noisy channel does not improve SIX actual victories

**Corrected three-job original-game workflow: all passed.** [GitHub Actions 47977708615](https://github.com/udeudeude/solving-count-to-10/actions/runs/47977708615) has both prospective 200-game SIX STANDARD cohorts and the independent skeptical/one-card original-deal posterior tests. [Frozen experimental charter and transparent repair](H252_FROZEN_NOISY_COHERENT_SIX_PROTOCOL.md) | [source](h252_noisy_coherent_six.py) | [tests](test_h252_noisy_coherent_six.py).

| Independent original 30-card SIX cohort | Frozen H196 actual wins | H252 actual wins | H252 rescues | H252 regressions | Changed r1 game traces |
|---|---:|---:|---:|---:|---:|
| 1759600000..1759600199 | 52/200 | 51/200 | 1 | 2 | 16 |
| 1760600000..1760600199 | 39/200 | 39/200 | 0 | 0 | 19 |
| **Combined** | **91/400** | **90/400** | **1** | **2** | **35** |

Pooled exact two-sided discordant-pair probability = **1**. Before the fourth-round changed-policy exact terminal optimizer, the H251 intervention changed only **38 obsolete r1 actions in 35 games** (92/400 qualified at the public target). Across all rounds it altered **40/400 complete public traces**. The candidate never spent an extra useful card on its one-round signaling substitution, and all original-deck one-card public counting outcomes were independently replayed.

The initial workflow [47971969673](https://github.com/udeudeude/solving-count-to-10/actions/runs/47971969673) had a real error, **not** a negative 400-game outcome: when a changed-policy posterior was capped, it erroneously fell back to H122's historical unaltered H116 posterior and rejected the private hand. The precise capped-path fix is documented [in the frozen charter](H252_FROZEN_NOISY_COHERENT_SIX_PROTOCOL.md), verified by a new explicit fallback regression test, and committed [here](https://github.com/udeudeude/solving-count-to-10/commit/fa78b4a1fd39c2c8d68e40d1a3f79893f1b8e90b) and [here](https://github.com/udeudeude/solving-count-to-10/commit/87ace01e8e4662d8863495d2553ec42486cf82d0). The originally registered seed blocks, H251 rule and prospective promotion gate were NOT altered after outcomes. Corrected rerun is fully passing.

Original-game failure/witness seeds: rescue **1759600031**, regression **1759600057**; second independent cohort contains no discordant actual outcomes. Both cohorts fail the preregistered requirement of positive gains; independent larger holdouts are **not** warranted. A weaker form of early information that preserves useful cards did not yield a real winning advantage against H196.

This also reinforces the need to distinguish **physical signaling, audience information, computational posterior quality, and actual victory**. Later H253/H254 and H255 findings address the first two but do not retroactively change this H252 experiment.

**Champions unchanged:** FOUR H220, FIVE H216, SIX H196. No THREE computation in this experiment.