# H393 completed: prospective original-deck FIVE/SIX private-slot opportunity census

All **five** [H389 source jobs passed](https://github.com/udeudeude/solving-count-to-10/actions/runs/48525441639), including skeptic, TWO completely separate 10,000-original-deal FIVE jobs, and TWO completely separate 10,000-original-deal SIX jobs. The source independently validated original-deck rules, 1 card per active seat and equal 6-card FIVE / 5-card SIX hands, public attributable prior play, private three-copy certificates, and independently physically replayed the full unchanged champion for 12 real originals in each source block. A separate JavaScript verifier extracted source records directly from four job logs, independently decoded all 40,000 per-seed binary flags and verified source counts and invariants. This is **an opportunity census, not any new live whole-game strategy or victory claim**.

## Results, two disjoint 10,000-deal blocks per count

| Early diagnostic, 20,000 original deals per count | FIVE H216, after 3 rounds | SIX H196, after 2 rounds |
| --- | ---: | ---: |
| Already won before checkpoint | 411 | 23 |
| A seat owns all remaining copies of **3 distinct needed ranks** (strict mandatory timing) | **390** | **48** |
| Champion actually chooses a card inconsistent with strict immediate rank order | **213** | **1** |
| At least two privately monopolized needed ranks (one-slot slack or tighter) | **6,354** | **2,483** |
| Two-rank near-tight events without strict three-rank saturation | **5,964** | **2,435** |

Per cohort, FIVE strict candidate action changes were **117/10,000** and **96/10,000**, SIX **0/10,000** and **1/10,000**. Therefore any *otherwise identical* single-cut strategy changing play only when this exact strict three-slot certificate contradicts H216/H196 can rescue **at most 213/20,000=1.065%** FIVE deals, and **1/20,000=0.005%** SIX deals in these exact tested physical deals. This is an *empirical finite-sample opportunity ceiling*, not a universal win-rate bound or guaranteed rescues. The huge SIX mismatch tells us **rebuilding a costly SIX three-slot strict-only posterior is currently unjustified**. FIVE has a real but sparse opportunity.

The much larger non-strict **one-slack** populations (29.82% FIVE, 12.18% SIX) are where the next mechanism must operate. However, privately monopolizing two needed numbers with three rounds left does not by itself require playing the lower one immediately. The separately proved [H390 rank-count time-window theorem](H390_PRIVATE_RANK_TIME_WINDOWS_THEOREM.md) can establish immediate necessity in such cases if all feasible increasing own rank appointments put that number in the next round. H391 is frozen to measure this stricter *window-forcing*, rather than using a logically invalid shortcut.

A concrete FIVE source witness seed **20402700051** has after 3 rounds public target3, seat0 privately monopolizes ranks4,7,8 (its necessary certificate ranks), but H216 would play 7; a strict three-slot certificate forces playing 4 now. This is a genuine no-talk choice discrepancy, not evidence that it will rescue the complete game. A SIX witness seed **20402828649** has public target1, seat1 privately holds all remaining copies of 4,5,6 but H196 would play6; the strict certificate says 4, yet the public prefix may already be impossible even if that local rank constraint holds.

## Reproducibility and follow-up

- Raw original literal FOUR job records + independently counted per-deal flags: [H393 original source archive](H393_VERIFIED_H389_ORIGINAL_RECORDS.json).
- Frozen original charter [H389](H389_FROZEN_FIVE_SIX_EARLY_SLOT_CENSUS.md), source [h389_early_slot_census.py](h389_early_slot_census.py), independently written first-prefix tests [test_h389_early_slot_census.py](test_h389_early_slot_census.py).
- [H391 frozen ALL FOUR/FIVE/SIX earlier private Hall-window census](H391_FROZEN_ALL_COUNT_EARLY_HALL_CENSUS.md) will distinguish window-forced from already-impossible cases on six 10,000-deal blocks. It does not consume any untouched championship holdout.
- No three-player optimization, no posterior borrowing and no new champion from H389. Qualified champions unchanged pending H388 untouched FOUR confirmation: H262, H216, H196.
