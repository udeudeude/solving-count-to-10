# H267 COMPLETE: Five-player improvement did not replicate; SIX loses net wins

Date 2026-12-08. [Preregistered protocol](H267_FROZEN_ROTATE_NEXT_PROTOCOL.md) · [run](https://github.com/udeudeude/solving-count-to-10/actions/runs/48011317228).

All **four actual original-deck paired jobs completed successfully** and independently replayed all **1,600 full games** with one attributable card per seat. The workflow was initially red solely because two skeptical tests incorrectly invoked the H267 class with its invalid default mode ("rotate" instead of frozen "rotate_next"). The physical-game runs explicitly supplied the correct `"rotate_next"` mode. Tests are now repaired to specify the frozen mode explicitly; the trial's implementation and random deals are unchanged.

| Players | Seed | Games | Champion victories | H267 victories | Rescues | Regressions |
|---|---:|---:|---:|---:|---:|---:|
| FIVE | 1861500000 | 400 | 209 | 205 | 16 | 20 |
| FIVE | 1862500000 | 400 | 196 | 206 | 25 | 15 |
| FIVE total | | **800** | **405** | **411** | **41** | **35** |
| SIX | 1861600000 | 400 | 89 | 83 | 7 | 13 |
| SIX | 1862600000 | 400 | 97 | 94 | 8 | 11 |
| SIX total | | **800** | **186** | **177** | **15** | **24** |

Exact two-sided paired binomial discordance p: FIVE **0.5665734424**, SIX **0.1995908669**. Neither satisfies frozen development gate (both blocks positive and p < .01); do not run or reuse holdout seeds. FIVE's encouraging first cohort was cancelled by the second. SIX had regressions in both blocks. Physical source-trigger opportunities: FIVE **257/800**, nominee holder **158/257**, changed third-last actions **232**; SIX **199/800**, holder **65/199**, changed actions **129**. These occupancy counts are retrospective auditor labels; do not mistake them for whole-game victories.

Examples: FIVE first-seed-block rescue **1861500020** and regression **1861500001**; second-block rescue **1862500081** and regression **1862500005**. SIX first-block rescue **1861600000** and regression **1861600025**; second-block rescue **1862600111** and regression **1862600009**.

**Interpretation:** posterior-aware exclusive target play does not guarantee better whole-game performance. The SIX nominee occupancy was only 65 of 199 public triggers, whereas separate H266 source games suggested the public least-exposed role could hold target more often and exact substitutions cost fewer successor cards. That different strategy is prospectively frozen as H268 and must face new full-game comparisons. Confirmed champions FOUR H262, FIVE H216, SIX H196. Original H267 frozen experiment not modified retrospectively.
