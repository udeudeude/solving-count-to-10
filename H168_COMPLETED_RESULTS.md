# H168 VERIFIED: bilateral block-codebook coordination beats H165's local objective, but not yet actual wins

**2026-12-06.** [All three H168 jobs PASSED](https://github.com/udeudeude/solving-count-to-10/actions/runs/47649043414): 28 skeptical/exhaustive/physical original-engine tests plus two independently seeded n120 SIX STANDARD cohorts. Frozen pre-outcome [protocol](H168_BIPARTITE_CODEBOOK_PROTOCOL.md); [code](h168_block_codebook_six.py); [theorem](H168_TWO_SEAT_CODEBOOK_THEOREM.md); [tests](test_h168_block_codebook_six.py).

## Original one-card physical victories

| Cohort | H126 champion | H165 one-entry-pair | H168 block-pair |
|---|---:|---:|---:|
| 968600000..119 | 24 / 120 | 24 / 120 | 24 / 120 |
| 969600000..119 | 27 / 120 | 28 / 120 | 29 / 120 |
| **Combined** | **51 / 240** | **52 / 240** | **53 / 240** |

H168 versus H126: six rescued games, four sacrificed games, +2 net / 240 = **+0.833 percentage points** (approximate paired 95% interval **-1.752 to +3.419** points, exact two-sided paired p = **0.75390625**). This is **inconclusive development**, NOT a promotion. Cohort A rescue seed 968600061, regression 968600092; cohort B rescue 969600019, regression 969600017. H165 versus H126 had +1/240 net (0 rescues/regressions in A; 2/1 in B).

## Exact ORIGINAL labeled-deal conditional payoffs

| Metric | Cohort A | Cohort B | Combined |
|---|---:|---:|---:|
| Eligible under-cap public histories | 34 | 34 | 68 |
| Block strictly better than H165 objective | 17 | 18 | **35** |
| Block strictly better than H126 objective | 21 | 25 | **46** |
| Histories with at least one truncated two-seat search | 15 | 16 | **31** |
| All-deal mean H165 gain over H126 | 0.09404 points | 0.20322 points | **0.14863 points** |
| All-deal mean H168 gain over H126 | 0.23328 points | 0.50738 points | **0.37033 points** |
| Mean H168 gain on 68 measured histories | 0.82335 points | 1.79077 points | **1.30706 points** |

Of 240 original deals: 166 public prefixes could not be planned under exact cap/physical feasibility; 68 were computed; six games already ended before the fourth-round cutoff. These categories must not be conflated. The exact all-deal mathematical improvement over H165 was **0.22170 percentage points** for sampled histories, conditional on correct original physical-deal posterior and the fixed first three rounds. The pair-block planner strictly dominates H165's two-entry candidate for every measurable prefix *under that objective*, by construction and independently recomputed posterior win mass. It does NOT promise a win on each physical deal, and measured actual gain was too small to establish an improvement.

The restriction matters: **31/68** measured histories had at least one bilateral search with more than 12 active bits on the smaller side, explicitly capped. Those histories are *not* globally pair-optimal; their scores are still exact for the evaluated codebook. All 28 skeptical tests passed, including exhaustive small integer quadratic objective, three-entry AND-gate witness, and independent original-engine replay for FOUR unequal 8/8/7/7, FIVE 6x5 and SIX 5x6. The original public six-seat historical posterior and entire integer weighted win score are independently reconstructed.

## Counterintuitive hypotheses verdict

- H168a **supported mathematically and empirically on public states**: flipping several possible responses in the *same* seat, even though that seat can hold only one such private pair, can improve joint expected success beyond H165. Witnesses 968600002 and 969600017.
- H168b **still open** as a population claim: a clear conditional mathematical improvement translated to only 2 net victories in 240 physical deals, consistent with the forecast that high-order endgame improvement offers limited full-game leverage.
- H168c **confirmed operationally**: 31 under-cap histories required truncation in at least one seat-pair search, motivating branch-and-bound or an exact solver if computationally justified.
- H168 does not affect SIX's first-three-round physical feasible opening ceiling. It cannot repair early irreversible rank exhaustion.

**Champions unchanged:** FOUR H154, FIVE H156, SIX H126. Eleven historically independent confirmed improvements, no additional champion. H168 is a positive theorem/negative inconclusive victory experiment and evidence for more global codebook design, not a confirmed new winning protocol. Full repository test suite must be checked at H168's exact latest source head separately from focused jobs.
