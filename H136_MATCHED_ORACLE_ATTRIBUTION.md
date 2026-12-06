# H136: Matched physical champion-oracle failure attribution

## Why this experiment

H134's fixed-opening exact omniscient ceilings were computed on other
physical deals than H129/H127/H126's champion wins. Subtracting those
unpaired rates confounds sampling variation and the actual champion
coordination gap. H136 estimates the gap *on matched original deals*.

For each of FOUR, FIVE, SIX one-card STANDARD, run two new independent
2,000-deal physical cohorts, with the unmodified source game and the
current independently confirmed champion. Freeze the entire champion
public opening (6, 4, 3 rounds respectively), evaluate whether the
actual champion wins C, and enumerate all physically legal remaining
two-round joint choices given hidden cards to compute a centralized,
**offline only** feasibility indicator F.

**Exact theorem:** C <= F for every original deal. Partition n into
three disjoint classes: champion successes C, champion failures with F=1
(physically feasible despite decentralized failure), and F=0 (physically
irrecoverable). Their counts must sum to n. The matched F-C mean
measures the precise empirical fixed-opening lost opportunity, but
does NOT claim that a playable protocol can attain it.

For every public first-portion history, derive D: the first round
all three copies of some not-yet-passed rank have been played. D is
known to all players from public attributable plays alone and is a
mathematically sufficient, irreversible loss certificate. If D occurs,
future improvements from *any* terminal coordinator are impossible.
Record D's first round and rank, and distinguish public D from subtler
F=0 circumstances.

**Unorthodox, falsifiable hypothesis:** large-group losses are
concentrated in one early *timing* window. Rescuing public fatal-rank
events there, rather than improving already overoptimized final rounds,
may be more effective. This hypothesis is not a new strategy or
performance claim.

## Frozen reproducibility

FOUR seed blocks 864400000 and 865400000; FIVE 864500000 and
865500000; SIX 864600000 and 865600000; n=2000 per block. There is
no data-dependent strategy selection. Verify original-source opening
equality on every physical deal and independent original transcript
replay on the first 30 per cohort. FOUR preserves the original 8/8/7/7
unequal hands; all active seats select one rank simultaneously, with
public attributable selections and no post-deal discussion.

Source: [h136_matched_oracle_attribution.py](h136_matched_oracle_attribution.py).
Tests: [test_h136_matched_oracle_attribution.py](test_h136_matched_oracle_attribution.py).
Workflow: [.github/workflows/h136-matched-oracle-standard.yml](.github/workflows/h136-matched-oracle-standard.yml).

This is an offline diagnostic, not an independent candidate holdout.
No champion changes are justified from it alone.

## Partial independently verified results: FOUR (2026-12-06 UTC)

[H136 24 original-source skeptical tests and both disjoint FOUR n2,000 jobs passed](https://github.com/udeudeude/solving-count-to-10/actions/runs/47593249805). FIVE/SIX physical cohort results were still running at this writing and must not be inferred. Initial tests caught an erroneous early-victory residual-size assertion: a player may still hold more than two cards if the game ended *before* the cutoff. The [repair](https://github.com/udeudeude/solving-count-to-10/commit/1efbefa49dfd31072a323adf9594f60980c60957) correctly guards that assertion by unfinished game state and reran the full dedicated skeptical suite successfully.

| Original 4-player physical sample | Champion successes | Omniscient feasible | Feasible but champion lost | Impossible | Won before cutoff |
| --- | ---: | ---: | ---: | ---: | ---: |
| 864400000..864401999 | 1,464 | 1,469 | 5 | 531 | 1,068 |
| 865400000..865401999 | 1,463 | 1,470 | 7 | 530 | 1,077 |
| **Pooled 4,000** | **2,927 (73.175%)** | **2,939 (73.475%)** | **12 (0.300 points)** | **1,061** | **2,145** |

Of the 2,939 physically feasible games, 2,145 were already won by the six-round cutoff; 794 were still playing but feasible. The existing H129 decentralized team won **782/794 = 98.4887%** of those late-feasible opportunities. This proves the near-saturation on the **matched sample**, not just a comparison of rates measured on different deal cohorts. Approximate binomial 95% uncertainty on the 12/4,000 matched-gap fraction is **0.300 ± 0.170 percentage points**. There is no claim that the full-information 12 are all implementably rescuable.

First PUBLIC exhaustion of a future-needed rank occurred at these cutoff opening rounds: **round 1: 24, round 2: 62, round 3: 205, round 4: 209, round 5: 279, round 6: 148**, total **927** of the 1,061 physically impossible deals. The remaining 134 impossible deals lacked that public certificate. In 693 of those 927 rank-deaths, the very first fatal event was during rounds 3-5 (74.76%). Earliest physically feasible champion defeats: seed **864400099** and **865400025**. Nontrivial impossible witnesses without publicly depleted future rank: **864400035** and **865400009**.

The causal lead for future legal protocol research is first to test rank-preserving opening decisions in rounds 3-5 of FOUR, without copying the omniscient oracle into any acting policy. This is a targeted research hypothesis, not an independently measured improvement.
