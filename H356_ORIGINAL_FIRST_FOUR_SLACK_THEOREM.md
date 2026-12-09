# H356: Exact fourth-rank first-turn slack theorem, a reversal among FOUR/FIVE/SIX

**9 December 2026.** [Independent full exact original-deck C++ extension](h356_first_four_rank_slack_exact.cpp) · [H355 independently verified 60,000 physical openings and 12,000 complete naive-reference games](H355_RAW_VALIDATED_ALL_COUNTS.json) · [seven independently passing H355 source jobs](https://github.com/udeudeude/solving-count-to-10/actions/runs/48409805554).

## Deterministic pointwise FOUR theorem

On any **single simultaneous FOUR reveal** in which ranks1,2,3 are all each played exactly once, these three plays occupy **three distinct players**. Exactly **one** remaining player could play rank4. The H352/H353 baseline fallback, which plays the smallest held card >=4 when no low-rank certificate triggers, therefore counts rank4 whenever rank4 is physically available to be played in that row. Any *fourth-rank-only* authorization filter that keeps the first-three moves unchanged **cannot rescue a single first-through-four failure**. It can only maintain or reduce immediate first-four success. This conclusion holds *pointwise* without probabilistic assumptions, whether initial FOUR hands have 8 or 7 cards.

FIVE and SIX differ: after three unique rank1..3 plays there are respectively TWO or THREE leftover seats. More than one can dump rank4 simultaneously. A rank4 single nominee plus private two-copy monopoly certificate can turn double/triple failure into a unique rank4 play. This is the **number-of-free-seats threshold**, not a mysterious optimization artefact.

## Exact original physical calculation

With H353's rank1/2/3 chart in FOUR and H352's in FIVE/SIX, the H356 new C++17 enumerator scores every nonzero rank1..4 physical occupancy assignment, using the exact original 30-slot weight. Denominator **31,967,895,960,000** across all counts. The baseline includes all unassigned players choosing rank4 whenever they hold it. Rank4 shield nominates the best previously unused seat (FOUR3, FIVE4, SIX4). Here are the exact original-population results:

| Players | Unprotected minimum-rank4 first-through4 | Protected idle-seat first-through4 | Difference, percentage points | Baseline rank4 triple extinction | Protected rank4 triple extinction |
| --- | ---: | ---: | ---: | ---: | ---: |
| FOUR | **7,003,272,989,440 / D = 21.9072%** | 5,104,120,891,520 / D = 15.9664% | **−5.9408** | 125,142,832,640 / D = 0.3915% | **0, exactly** |
| FIVE | **5,226,927,816,000 / D = 16.3505%** | 4,462,723,920,000 / D = 13.9600% | **−2.3905** | 1,485,846,806,400 / D = 4.6479% | **0, exactly** |
| SIX | 3,251,967,810,000 / D = 10.1726% | **3,613,787,620,000 / D = 11.3044%** | **+1.1318** | 4,562,955,780,000 / D = 14.2736% | **0, exactly** |

In FOUR's exact original prior, rank4 shielding has **zero paired rescues** of a missed first-four chain and 1,899,152,097,920 weighted paired regressions. In FIVE, 1,638,457,675,200 rescue versus 2,402,661,571,200 regression. In SIX, 2,056,214,812,500 rescue versus 1,694,395,002,500 regression. This is a fully exact population-level **sign reversal** under the same type of charter: actively protect rank4 for SIX opening progress, but prefer unprotected rank4 for immediate opening progress in FOUR/FIVE.

## Independently verified physical source follow-up

H355's six fresh disjoint original 10,000-deal blocks, n=20,000 per count, independently confirmed the predicted directions:

| Players | Unprotected through4 | Protected through4 | Original unprotected rank4 triple | Protected rank4 triple |
| --- | ---: | ---: | ---: | ---: |
| FOUR | 4,306/20k | 3,119/20k | 70/20k | **0** |
| FIVE | 3,321/20k | 2,838/20k | 932/20k | **0** |
| SIX | 2,024/20k | **2,265/20k** | 2,867/20k | **0** |

Paired exact two-sided tests for protected versus baseline first-four: FOUR 0 rescues/1187 regressions (extremely significant against protection); FIVE 1016/1499, p=5.38e-22; SIX 1301/1060, **p=7.68e-7 for protection**. Every result is from actual, disjoint originally shuffled 30-card decks. Independent physical replay and code-privacy skeptical checks all passed.

The same source ran **4,000 genuinely complete, independent-physically-replayed real-standard games per count** under a common **weak, unconditioned lowest-useful continuation** for all four opening arms. Protected circular-filler versus unprotected smallest-filler total victories were FOUR **428 vs453** (paired exact p=.106), FIVE **136 vs205** (p=1.65e-6, protected worse), SIX **68 vs91** (p=.054, inconclusive). **Crucial contrast:** SIX's provable elimination of rank4 triple exhaustion and improved immediate four-rank chain did NOT produce a demonstrated whole-game advantage under the same weak future policy. The prior true original-deck Bayesian champion posteriors are not valid for a changed opening, and were never transferred. These results neither promote nor demote qualified FOUR H262 / FIVE H216 / SIX H196.

## Practical significance

The number of *free players after a prefix* determines whether restrictions can make the next target uniquely playable **in the very same simultaneous reveal**. FOUR has zero rank4 rescue capacity after 1..3 count. FIVE/SIX have positive capacity, but FIVE's collision prevention is outweighed in this family by lost unprotected singleton plays; SIX's higher collision pressure reverses that balance. New full-game proposals should separate (a) collision-free first-row certificate, (b) immediate count momentum, and (c) future card resource/information cost. No one of these is an interchangeable proxy for winning.

H356's new independent exact-baseline source job is separate from H355's already completed experimental jobs, so the expensive H355 original 60,000-deal cohorts need not be rerun to test the mathematical extension. No untouched championship holdouts or three-player optimization were used.
