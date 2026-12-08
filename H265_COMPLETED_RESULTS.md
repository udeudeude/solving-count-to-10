# H265 COMPLETED: FIVE/SIX public third-last rank mutex trials

Date: 2026-12-08. [Frozen prospective charter](H265_FROZEN_PUBLIC_RANK_MUTEX.md) · [source](h265_rank_mutex_standard.py) · [skeptical tests](test_h265_rank_mutex_standard.py) · [raw four original-deck cohorts](H265_RAW_COHORTS.json) · [corrected five-job successful run](https://github.com/udeudeude/solving-count-to-10/actions/runs/48001947452).

All FOUR original 300-deal FIVE/SIX paired cohorts and skeptical engine tests completed successfully. A previous SIX execution legitimately failed due to a stale H122 opening reference under changed public histories; the corrected H116 reference [fix](https://github.com/udeudeude/solving-count-to-10/commit/38ff4e6f850ea3005053d8a45e6e3f73efedf56b) produced two successful independent SIX jobs. The altered opening uses one own card per seat and the exact Bayesian cutoff is conditioned on the altered public original-deck history. No opponent unplayed cards are read by the live policy.

| Players | Cohorts | Champion | Rotate owner | Rotate rescues/regressions; exact paired p | Following prior rank spender | Following rescues/regressions; exact paired p |
|---|---:|---:|---:|---|---:|---|
| FIVE | 2×300 | 328/600 | **336/600** | **18/10**, p=0.1849333420 | 314/600 | 20/34, p=0.0759047295 |
| SIX | 2×300 | **151/600** | 138/600 | **9/22**, p=0.02944937348 | 142/600 | 12/21, p=0.16275565745 |

The SIX rotation's lower success is statistically detectable at a conventional 5% exploratory threshold, but does not meet a strict multiplicity-adjusted promotion gate; the FIFE rotation's positive +8 is not significant. Both SIX nominator modes lose in both 300-game cohorts. **No champion promotion**: FOUR H262, FIVE H216, SIX H196.

## Owner coverage conditional on publicly triggered histories

All counts refer to *ordinary champion histories* at the third-last round, conditioned on precisely one public copy of target already spent. Coverage uses the original physical deal **after the game** to label whether a public nominee held a surviving target card; it is not a playable oracle.

| Players | Publicly eligible games | Rotate nominated holder | Next-after-prior-spender nominated holder | Champion defeats among eligible |
|---|---:|---:|---:|---:|
| FIVE | 205 | **138 (67.32%)** | 34 (16.59%) | 90 |
| SIX | 139 | **58 (41.73%)** | 44 (31.65%) | 102 |

A deliberately uniformly selected nominee would own at least one of the two surviving copies with probability at most **2/players**, that is 40% in FIVE and 33⅓% in SIX, pointwise for every possible private allocation. The rotating choice exceeds those policy-blind benchmarks in observed original champion histories. This points to publicly informative correlations from the base counting policy, not uniformly dispersed cards and not a causal guarantee of winning. In SIX, rotation's high relative owner coverage did **not** rescue its complete-game strategy: 9 rescues versus 22 regressions.

### Independently replayed failure witnesses

SIX rotate rescues: 1831600028, 1832600001; regressions 1831600037, 1832600004. SIX following-spender rescues: 1831600088, 1832600074; regressions 1831600037, 1832600004. FIVE witness seeds are in [the interim report](H265_INTERIM_RESULTS.md). Every seed is *development data*, never a fresh holdout.

## Verdict and next falsifier

**Mathematical:** Under FIVE/SIX third-last capacity-three geometry, if the designated seat holds a surviving current-target copy, it alone plays that target because all other holders of at most two copies have a non-target alternative. This is only a conditional single-round statement.

**Empirical:** Improved holder nomination does not imply improved actual win rate. Spending useful successors as fallback, or silence when the nominee lacks a target, can destroy continuation even when immediate uniqueness improves.

**Next:** A prospective H266 original physical census of candidate public nominations with paired *immediate count and resource* counterfactuals; do not yet build a changed-policy Bayesian challenger based merely on target ownership. Use entirely different seed blocks and preserve after-game-only physical auditing. Reserve new untouched seeds for true wins if an actionable nominee and fallback rule emerge. No THREE research this cycle.
