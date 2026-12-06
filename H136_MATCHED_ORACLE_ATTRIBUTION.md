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
