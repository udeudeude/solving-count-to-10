# H320 independently verified: early counting-chain destruction explains much of the FOUR/FIVE charter cost

**2026-12-09.** All seven [source-pinned jobs PASS](https://github.com/udeudeude/solving-count-to-10/actions/runs/48260140801): the skeptical original one-card engine suite and both independent new 10,000-deal matched opening blocks for each of FOUR/FIVE/SIX. Source-verbatim [six-cohort archive](H320_RAW_COHORTS.json), preregistration [H320_FROZEN_OPENING_CHAIN_DIAGNOSTIC.md](H320_FROZEN_OPENING_CHAIN_DIAGNOSTIC.md), [executable auditor](h320_opening_chain_audit.py). This is **60,000 complete original physical deals with first-round decisions only**, NOT 60,000 whole-game simulations. No championship holdout consumed.

## First-round count progression on 20,000 new original deals per count

Columns uniquely count rank 1, consecutively count ranks 1 and 2, consecutively count ranks 1–3, and total immediate ranks counted per deal. All are observed from one simultaneous attributable first-round play by every active player.

| Players | First-round policy | Count 1 | Count 1–2 | Count 1–3 | Mean ranks counted | Any rank triple extinct |
|---|---|---:|---:|---:|---:|---:|
| 4 | champion | 15330/20,000 | 8661/20,000 | 4502/20,000 | 1.535 | 10/20,000 |
| 4 | low | 15330/20,000 | 7389/20,000 | 2314/20,000 | 1.279 | 0/20,000 |
| 4 | duplicate_cyclic | 15330/20,000 | 5454/20,000 | 836/20,000 | 1.088 | 0/20,000 |
| 5 | champion | 13915/20,000 | 7658/20,000 | 4145/20,000 | 1.435 | 119/20,000 |
| 5 | low | 13915/20,000 | 7580/20,000 | 3396/20,000 | 1.312 | 5/20,000 |
| 5 | duplicate_cyclic | 13915/20,000 | 5523/20,000 | 1047/20,000 | 1.036 | 56/20,000 |
| 6 | champion | 8904/20,000 | 4872/20,000 | 2855/20,000 | 0.961 | 2094/20,000 |
| 6 | low | 12486/20,000 | 7051/20,000 | 3847/20,000 | 1.308 | 166/20,000 |
| 6 | duplicate_cyclic | 12486/20,000 | 6770/20,000 | 3518/20,000 | 1.243 | 118/20,000 |

**Major FOUR result:** H262 and *both* H319 alternatives agree on exactly **15,330 / 20,000 rank-one successes**; indeed their rank-one success agrees on **every one of the 20,000 matched deals**, not merely in frequency. Yet H262 counts ranks 1–3 immediately on **4,502** deals, versus low **2,314** and duplicate/cyclic **836**. Mean immediate progress falls from **1.535** to **1.279** and **1.088** ranks. This reveals a large *immediate counting-chain mechanism* hidden by the old rank-one-only diagnostic. It is consistent with H319's earlier severe complete-game deficits, but does not isolate their total causal contribution.

**FIVE:** All three policies again agree *deal by deal* on rank-one uniqueness (**13,915 / 20,000**). H216 immediately counts through rank 3 on **4,145** deals versus low **3,396** and duplicate/cyclic **1,047**. Their mean progress is **1.435**, **1.312** and **1.036** respectively. The low variant's near-tie in complete-game H318 must therefore be achieved through something other than better opening progress, plausibly reduced extinctions or downstream information. That hypothesis remains unproved.

**SIX reverses the direction:** H196 counts rank 1 in **8,904 / 20,000**, while H317's two alternatives count it in **12,486 / 20,000**; low immediately counts **1.308** ranks per deal versus H196's **0.961**. Despite this major improvement in opening *progress*, H317's earlier separately frozen complete games yielded no significant champion gain. Thus neither counting momentum nor rank preservation alone is sufficient to predict success. They must be valued against multi-round survival, information and terminal coordination.

## Paired same-deal mechanism checks

| Players | Alternative | Difference in total opening counted ranks / 20,000 | Alternative ahead / champion ahead on matched deals | Rank-one uniqueness alternative-only / champion-only |
|---|---|---:|---:|---:|
| 4 | low | -5120 | 3685 / 5963 | 0 / 0 |
| 4 | duplicate_cyclic | -8952 | 3247 / 7063 | 0 / 0 |
| 5 | low | -2460 | 3268 / 4293 | 0 / 0 |
| 5 | duplicate_cyclic | -7986 | 2747 / 5993 | 0 / 0 |
| 6 | low | 6940 | 8535 / 4803 | 6574 / 2992 |
| 6 | duplicate_cyclic | 5641 | 8418 / 4725 | 6574 / 2992 |

For FOUR/FIVE, the exact 20,000/20,000 per-deal rank-one agreement is now strengthened to the **independently verified H321 pointwise theorem**: current champion and charter rank-one claimant maps are identical on all legal initial local hands. All [H321 exhaustive Actions verification](https://github.com/udeudeude/solving-count-to-10/actions/runs/48260363592) passed: 52,890 distinct legal FOUR seat-hand rank multisets and 22,275 FIVE, cross-checked independently by generating-function coefficients. See [H321 proof](H321_RANK_ONE_EQUIVALENCE_THEOREM.md). The H320 auditor independently verifies the integer tail-sum identity: immediate progress equals the sum of the indicators for contiguous unique chains through ranks 1–10, on every sample. All rows are physical, one-card, attributable and use the same source-dealt 30-card distribution; no real opponent hand enters any actual policy decision.

**Witnesses:** A FOUR low opening on seed **3321040001** changed the first move from champion cards (5,2,1,4), counting through rank 2, to (3,5,1,4), counting only 1. A FIVE low seed **3322050002** changed (3,2,1,4,5), counting 1–5, to (5,2,1,4,10), counting only 1–2. These are independently reproducible *opening* counterexamples, not assertions about full-game wins.

### Interpretation, scope and follow-up

1. **Empirical:** The two separately frozen 10,000-deal blocks for each count show consistent directional momentum differences. Matching the count-one frequency is a dangerously incomplete opening metric.
2. **Mathematical:** The chain tail-sum identity is exact; H321 has separately proved and source-verified exact rank-one claimant-map equivalence for FOUR/FIVE. The 20,000 opening samples alone would not have proved the all-hand statement.
3. **Next experiment:** Optimize a small public-history-dependent prescription that preserves H262/H216's **contiguous multi-rank chain** while conditionally reducing later unavoidable extinction; SIX instead needs to test why better first-round progress is offset by later failures. Full-game comparisons need new paired seeds, original-policy-conditioned final posterior, independent replay and untouched promotion holdouts.

Champions remain FOUR H262, FIVE H216, SIX H196; no THREE computation; zero new championship promotions in this diagnostic.
