# H311: exact private low-rank concentration census in original STANDARD deals

**Mathematical theorem, independently enumerated 2026-12-08.** Intended to characterize the *pre-registered* H310 hybrid before any whole-game outcomes, not to tune H310 from results. Four-, five-, and six-player STANDARD only. The original deck has exactly three copies each of ranks 1 and 2 among 30 slots, with equal physical-rank-slot probability and fixed seat sizes FOUR (8,8,7,7), FIVE (6,6,6,6,6), SIX (5,5,5,5,5,5). Each initial six-low-card placement has exactly C(30,3)*C(27,3) = **11,875,500** possible outcomes.

Define K to be the number of player hands that hold **two or three copies of rank 1 OR two or three copies of rank 2**. This is *exactly* the number of seats whose local first-round H310 **concentrated** arm consults H292 rather than H196. In the complementary **dispersed** arm,  n-K seats consult H292. Consulting a different codebook need not mean the actual chosen card differs.

| STANDARD seats | Exact K=0 mass | Exact K=1 mass | Exact K=2 mass | At least one concentrating seat | Expected K |
|---|---:|---:|---:|---:|---:|
| FOUR | 2,047,808 | 6,402,984 | 3,424,708 | 82.7560% | 1.1159446 |
| FIVE | 3,380,400 | 6,138,100 | 2,357,000 | 71.5347% | 0.9138226 |
| SIX | 4,522,500 | 5,691,000 | 1,662,000 | 61.9174% | 0.7591259 |

Each first three-column count is divided by the same exact denominator 11,875,500 to obtain its probability. K cannot exceed two because at most one seat can hold >=2 copies of a given three-copy rank. Thus in SIX **38.0826%** of original deals have *no* privately concentrating seat: the entire concentrated arm's first round uses the H196 reference, while the dispersed arm's first round sends all six seats through the H292 codebook. On the other 61.9174%, concentrated invokes H292 at only one or two seats. This predicts a very uneven frequency of private codebook mixing between the two arms, *not* a difference in victory rates.

## Exact proof and independent checks

Let s_i be seat i's physical hand size, a_i its rank-1 count and b_i its rank-2 count. Sum a_i = sum b_i = 3, and a_i+b_i <= s_i. The number of original rank-slot assignments realizing these multiplicities is the integer

product_i [ C(s_i,a_i) C(s_i-a_i,b_i) ].

Every assignment of rank-1 slots followed by rank-2 slots is equally likely. Sum these products for K = number of indices with a_i>=2 OR b_i>=2. This is a finite exact combinatorial proof and produces the above counts. Independently, enumerate all C(30,3)=4060 literal rank-one slot triples; for each, count rank-two placements from the unoccupied capacities via the *different* 4060-triple construction. Both independently give the same three-category distribution for FOUR/FIVE/SIX, verified by [H311 executable](h311_mosaic_combinatorics.py) and [skeptical tests](test_h311_mosaic_combinatorics.py).

**Strategic implication (hypothesis, not theorem):** H310 is effectively comparing a mostly H196 first-round policy with a mostly H292 first-round policy, but with a few genuinely independent seat-specific exceptions. The full-game expectation and whether a public stalled-round branch helps cannot be inferred from K, and winner claims require the separate frozen [H310 actual-game trial](H310_FROZEN_PUBLIC_MOSAIC_SIX.md). No opponents' hidden cards are available to a live policy. No championship holdouts touched; champions FOUR H262, FIVE H216, SIX H196 remain unchanged.
