# H243 COMPLETE: natural incidence and decoding limits of obsolete-card public channels

**7 December 2026.** Priority: FOUR, FIVE, SIX original one-card STANDARD exclusively. Frozen [experiment protocol](H243_FROZEN_NATURAL_SIGNAL_CENSUS.md) | [complete raw counts and first-seed witnesses](H243_RAW_COHORTS.json) | [implementation](h243_natural_signal_census.py) | [skeptical tests](test_h243_natural_signal_census.py) | [original six cohort runs](https://github.com/udeudeude/solving-count-to-10/actions/runs/47934347321) | [corrected test run](https://github.com/udeudeude/solving-count-to-10/actions/runs/47934419913).

## Actual champion-game observations, NOT challenger victories

2,200 fully played original physical games from **six independently seeded, prospectively frozen cohorts**. FOUR 2x400 H220, FIVE 2x400 H216, SIX 2x300 H196. All SIX original observational cohort jobs passed; the dedicated skeptical engine/certificate suite passed after correction of a typo **in the test file only**. The first workflow's initial skeptical job failed compilation due to a literal `\\n` accidentally inserted into a test, and that failure is preserved rather than disguised. [Correction](https://github.com/udeudeude/solving-count-to-10/commit/17d1976244dd0bd8bc102aae6e486164cd412e8f) did not change experiment source, seed blocks, or cohort outputs.

An *obsolete candidate* means one player has two distinct cards below the current target while still able to play two turns. A *reversible swap* is more restrictive: in the ACTUAL champion trace that player played distinct obsolete ranks on consecutive turns. Swapping those two choices in an **offline counterfactual with every other seat's actions held fixed** preserves both counting targets and the complete residual physical multiset after the second turn. It does not assert that the entire team will react harmlessly to a new signal.

| STANDARD | Champion actual victories | At least one two-obsolete candidate | At least one reversible two-round swap | Private future-rank monopoly + swap | Monopoly + rotating public owner + swap |
|---|---:|---:|---:|---:|---:|
| **FOUR** | 628/800 (78.50%) | **609/800 (76.13%)** | **407/800 (50.88%)** | 79/800 (9.88%) | 20/800 (2.50%) |
| **FIVE** | 408/800 (51.00%) | **487/800 (60.88%)** | **355/800 (44.38%)** | 60/800 (7.50%) | 12/800 (1.50%) |
| **SIX** | 135/600 (22.50%) | **271/600 (45.17%)** | **218/600 (36.33%)** | **4/600 (0.67%)** | **0/600** |

95% Wilson intervals, respectively, for candidate and reversible-swap prevalence: FOUR 73.05–78.95% / 47.41–54.33%; FIVE 57.45–64.20% / 40.97–47.84%; SIX 41.23–49.17% / 32.58–40.26%. These are marginal descriptive intervals, not confidence in a new strategy's efficacy.

**Independent-cohort consistency:**
- FOUR reversible games **207/400 and 200/400**; monopoly swaps 39 and 40.
- FIVE reversible games **177/400 and 178/400**; monopoly swaps 34 and 26.
- SIX reversible games **105/300 and 113/300**; monopoly swaps **2 and 2**, rotating owner **0 and 0**.

This directly answers the H242 prevalence question: action-level slack is common in every priority variant, but precisely the **private monopoly + rotating-owner** situation proposed as a natural signal is *almost absent* in SIX. FOUR/FIVE have more such opportunities, still only 1.5–2.5% of games after also requiring rotating ownership.

## Critical outcome-conditioned surprise: slack is unevenly located

| STANDARD | Fraction of champion victories with reversible swap | Fraction of champion defeats with reversible swap | Exploratory Fisher exact two-sided p |
|---|---:|---:|---:|
| FOUR | 317/628 (50.48%) | 90/172 (52.33%) | 0.731 |
| FIVE | 244/408 (59.80%) | **111/392 (28.32%)** | 2.79 × 10⁻¹⁹ |
| SIX | 75/135 (55.56%) | **143/465 (30.75%)** | 2.77 × 10⁻⁷ |

For FIVE/SIX, the natural reversible-signal channel is much more prevalent in games the incumbent **already wins** than in games it loses. This is a substantial descriptive association in both count-specific samples, but emphatically **NOT** a causal claim: public target progress, trajectories, and early completion jointly determine both outcome and measured availability. The p-values are exploratory, not a promotion test. The corresponding failure-conditioned *best conceivable* ceiling for a hypothetical policy able to rescue only champion defeats with one of these already-existing swaps is 111/800 (13.88 points) for FIVE and 143/600 (23.83 points) for SIX, even allowing perfect decoding and perfect rescue. These are generous conditional ceilings, not attainable predictions; changing an earlier policy would change the opportunities.

## The harder, new mathematical obstruction: TWO choices do not guarantee ONE bit

[Formal zero-error codebook theorem](H243_ZERO_ERROR_SIGNAL_THEOREM.md) | [finite exhaustive solver](h243_zero_error_codebook.py) | [passing skeptical workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/47934926655).

A sender's safe obsolete-action supports over different possible private hands must all admit **one globally agreed** binary rank decoder. For hands with exactly two safe rank choices, such a decoder exists if and only if the graph connecting these rank pairs is **bipartite**. Supports `{2,4}`, `{4,6}`, `{2,6}` are an odd cycle. Each private hand individually has two locally count-neutral choices, yet **all eight** two-color decoders fail on at least one hand. The best codebook covers only two of the three supports. This is proved exactly for that abstract support family, not claimed to be an observed support graph at a particular natural public prefix.

Theorem: switching two obsolete cards between consecutive turns is locally count- and resource-neutral with *other plays fixed*. Separately, the graph-coloring result proves that the existence of these local options alone does not establish a publicly decodable channel. **Availability, decodability, decision value, and actual victory conversion are four different research questions.**

## Audit, negative findings, and witnesses

The source independently checks the original 30-card counts, FOUR's unequal 8/8/7/7 and FIVE/SIX equal sizes, compulsory single publicly attributed play per active seat, exact singleton counting at every round, and a separately authored replay of champion wins. An offline auditor reconstructs cards from the fixed physical deal and public trace **after** the game: the acting policies are never supplied opponents' unplayed hands. No postdeal speech or reveals are introduced. Each reversible channel is re-evaluated under counterfactual exchanged ranks for two turns, and the unchanged physical resources asserted. The independent codebook tests (odd/even cycle and H242 fixed-pair checks) all passed.

Concrete reproducible first seeds: FOUR reversible 1741400000; no candidate 1741400003; monopoly swap 1741400008. FIVE reversible 1741500002; no candidate 1741500004; monopoly swap 1741500013. SIX reversible 1741600001; no candidate 1741600002; monopoly swap 1741600172. For full cohort-specific earliest witnesses and all counters see [raw JSON](H243_RAW_COHORTS.json). These are observational states, not constructed challenger rescue examples.

**No active new strategy, no new actual-win challenger, no untouched holdout, and NO champion promotion.** Champions remain FOUR H220 / FIVE H216 / SIX H196. No THREE computation. The true win counts above are incumbents, not claims of improvement. The candidate availability estimates and zero-error theorem are valuable distinctions, but an actual rescue policy must both publicly communicate action-relevant information and produce **correctly conditioned original-deal subsequent decisions**.

## Next discriminating experiment

On sampled *same-public-history* FOUR/FIVE/SIX information sets, reconstruct reachable own-hand safe-action support distributions under actual advance-agreed strategy, rather than pooling unrelated histories. Search global two/three-symbol codebooks and erasure-aware, timing-based protocols. Condition on *champion defeats*: sparse SIX monopoly-swaps suggest the stronger route may be **creating** an earlier signal or using public third-round role assignment, rather than exploiting naturally available private-monopoly swaps. Then freeze the full modified policy and original-deal posterior, measure paired actual wins per count, and reserve untouched independent holdouts. Do not reward maximizing signal count if it reduces victory.

**Pilot judgment:** The repeatable finding is common rank-obsolete physical slack and a precise decoder obstruction, plus a sharp FIVE/SIX outcome-conditioned discrepancy. It is not yet improved true-game win rate. Research progress is evidence and design discrimination, not number of commits.


## Final reproducibility cross-check

After fixing the test-only escaped-newline typo, [the second complete seven-job workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/47934419913) **passed all seven jobs** (six cohorts plus skeptical engine tests). An independent comparison of the full `H243_COMPLETE` result objects in that run against **each** of the initial six cohort jobs found **six of six exact matches, including all counters and first witness seeds**. This demonstrates deterministic rerun reproducibility, **not** another independent 2,200-game statistical sample. The first run remains archived with its initial test failure for transparency.
