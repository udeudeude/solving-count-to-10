# H605 exact zero-error coordination rectangles: connected winners need not mix safely

**December 12, 2026 local time. ALL FOUR independent original-game GitHub jobs passed**: [verification run49050678557](https://github.com/udeudeude/solving-count-to-10/actions/runs/49050678557), FOUR, FIVE, SIX full original physical reconstruction and the independent synthetic skeptical suite (255/255 distinct nonempty three-seat winning sets checked with a separate breadth-first minimum cover oracle). The fully frozen design predated the source run: [H605 preregistration](H605_FROZEN_RECTANGLE_COVER.md). Preserve [all 57 per-case original source results and exact witness rectangles](H605_CAPTURED_VERIFIED_RECTANGLE_COVERS.json).

Let **W** be the retrospectively known winning simultaneous penultimate joint actions at a fixed actual original deal prefix, allowing omniscient final-row cooperation. Define a safe **rectangle** as a Cartesian product of per-seat action subsets entirely inside W. If a shared mode chooses a safe rectangle and seats choose independently with positive probabilities on that rectangle, every resulting action wins. Let **K** be the minimum number of such rectangles needed to cover **ALL** of W, and **C** its number of one-seat-change winning connected components. Every rectangle is connected, so **C ≤ K ≤ |W|**. Exact exhaustive rectangle enumeration and optimal covering were independently checked on every nonempty subset of the 3-bit cube.

| Original variant | Previously selected cases | Components C, summed | Minimum modes K, summed | Cases K > C | Cases requiring >= 2 selector bits to *cover all W* | Maximum K |
|---|---:|---:|---:|---:|---:|---:|
| FOUR | 12 | 22 | 31 | **6** | 6 | 4 |
| FIVE | 15 | 24 | 27 | **2** | 3 | 4 |
| SIX | 30 | 77 | 88 | **6** | 13 | **7** |
| **Total** | 57 | 123 | 146 | **14/57** | 22 | **7** |

**Unexpected genuine original FOUR counterexample:** seed `20589340078` has TEN winning penultimate action rows, all in **one connected component**, yet its exact winning support requires **three distinct safe product rectangles**. Connectedness is not enough for safe independent mixing. Another FOUR case `20589340102` has C=1, K=2. These invalidate any heuristic substituting winner-graph connected components for coordination mode cover.

**Stronger SIX obstruction:** original seed `20589360034` has **C=5, K=7**, so reproducing every successful action with zero-error conditional product modes requires seven modes, encodable with **three fixed-length selector bits** in the hindsight model. Seeds `20589360035` (C=4, K=6) and `20589360036` (C=4, K=5) also require three bits. This does **NOT** mean three bits are necessary to *win the game*. If W were globally known, simply committing to one known winning row uses a single singleton rectangle and no random selector. K measures **full winning-support coverage**, not the cost of achieving a single winning outcome.

**Independent cross-check:** H605 finds K=1 in FOUR2/12, FIVE8/15 and SIX3/30 cases. Therefore K>1 in exactly 44/57, independently matching H604's source-verified 44 non-Cartesian winner sets, with every original seed's H597/H602 counts checked. No extra holdout dealing, no full-information live policy, no new champion.

**Practical mathematical correction:** [H606](H606_PUBLIC_RANDOMNESS_DERANDOMIZATION.md) shows that a shared public random seed independent of the unknown deal cannot outperform the *best deterministic complete preagreed protocol* in expected success over a fixed deal distribution. Public randomization can prevent *naive independent imitation* failures but is not the source of optimality; the hard part is legal private-type contingent, public-history-conditioned team codebooks. See [source](h605_rectangular_zero_error.py) and [tests](test_h605_rectangular_zero_error.py). Legal champions FOUR H384, FIVE H398, SIX H196 unchanged; all championship holdouts untouched, historical December 2-8 pilot unchanged.
