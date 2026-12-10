# H452 independently implemented ORIGINAL-deck filler-renewal census

2026-12-10. A completely separate physical game generator reimplemented outside game.py and H451 for skeptical testing, with **10,000 reproducible uniformly shuffled original 30-card deals each** for FOUR, FIVE and SIX. Every round draws exactly one uniformly random available card per active seat, never consults others' hidden cards, counts only simultaneous singletons in order, and confirms the H451 renewal identity plus the upper bound on harvest. FOUR uses exactly 7 whole rounds at most, 8/8/7/7 original hands, two cards left if unsuccessful; FIVE has 6, SIX has 5.

[Independent runnable code](h452_independent_renewal_census.py) and [literal pinned tests](test_h452_independent_renewal_census.py). First execution completed locally using Python 3 and the fixed source algorithm; independent [repository verifier workflow](https://github.com/udeudeude/solving-count-to-10/actions/workflows/h452-independent-renewal-census.yml) submitted separately.

| STANDARD | Physical original deals | Full physical rows | Rounds with progress | Newly harvested obsolete fillers | Obsolete cards played | Rows whose obsolete bank increased | First-round progress | First-round harvest |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| FOUR | 10,000 | 69,956 | 25,322 | 42,140 | 35,503 | 16,377 | 3,226 | 8,932 |
| FIVE | 10,000 | 59,940 | 24,206 | 39,015 | 38,715 | 13,686 | 3,645 | 10,944 |
| SIX | 10,000 | 49,920 | 21,791 | 37,095 | 36,615 | 11,988 | 4,026 | 12,932 |

**Observed random-policy frequency of a growing bank:** FOUR 16,377/69,956 = 23.41% of legal completed rows, FIVE 13,686/59,940 = 22.83%, SIX 11,988/49,920 = 24.02%. This independently supports the exact **nonmonotonic** bank result across many physical original games, not just a hand-designed witness. Each progressed first round may count more than one contiguous rank, so average first-round harvested fillers among progressing first rows exceeds two in all variants.

These random-policy simulations are **NOT paired championship comparisons**, do not establish a winning intervention, and cannot assess how often qualified champions produce the same renewal pattern. The purpose is independent verification of a mathematical accounting law, which applies to EVERY legal original game and ANY policy. In particular, it does not certify H450's prospective target-now scarcity coordinator, whose separate true champions-versus-challenger original trials must complete before any efficacy claim.

Proof and exact statement: [H451](H451_OBSOLETE_FILLER_RENEWAL_THEOREM.md). No three-player two-card optimization and no untouched champion confirmation sets consumed.
