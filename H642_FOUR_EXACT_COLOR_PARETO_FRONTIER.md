# H642: exact FOUR 16-chart Pareto frontier, 4000-fold less fatal risk with faster opening

December 13, 2026. **Original 30-card combinatorial theorem for a restricted PREDEAL first-row family, not complete-game wins.** FOUR plays seven legal simultaneous four-seat rows (8/8/7/7 initial hands; two never played). The prior H637 public nominated-singleton/private-two-copy chart for ranks1..3 is fixed: rank1 nominee short seat2, rank2 seat0, rank3 seats1+2. Whenever a seat cannot claim 1..3, it chooses its LOWEST or HIGHEST privately held rank 4..10, as fixed before dealing. There are exactly 16 possible public low/high assignments to four seats.

## Exact result

Integer rank-allocation dynamic programming, exhaustively across all 30 original labeled deal slots, computes (i) probability of losing all three cards of ANY still-needed rank4..10 in first row and (ii) probability that the FIRST simultaneous four plays contain exactly one copy each of 1,2,3,4 (count through rank4). All probabilities have the exact common denominator `30!/(3!)^10 = 4,386,797,336,285,844,480,000,000`. No random simulation is used to obtain the theorem.

| Public filler seats playing LOW | Fatal rank4..10 first-row risk | Count through rank4 |
| --- | ---: | ---: |
| Everyone (uniform LOW) | 0.3926649% | 21.90721% |
| Seats 0 and 2 (H637 alternating baseline) | 0.0001098144% | 5.54962% |
| **Seats 0 and 3 (new optimal two-low chart)** | **0.00009726946%** | **16.48938%** |

**Unusual finding:** Changing only WHICH pair of FOUR seats uses LOW, from (0,2) to (0,3), strictly improves BOTH of these exact first-row probabilities. The new scheme gives **2.971-times greater rank4 progress** and **11.42% smaller first-row fatal rank4..10 risk** than H637's previous alternating charter. Its fatal risk is **4036.9-fold lower** than uniform LOW. It does not pointwise dominate on every individual deal; these are probabilities under the original uniform deal distribution.

Across the COMPLETE set of 16 assignments, the exact integer **Pareto frontier** for minimizing first-row fatal risk and maximizing first-row rank4 progress contains masks **9,11,13,14,15** (bit s means seat s uses LOW). The **risk-minimizing masks are 6 and 9, tied**, but mask9 has much greater rank4 progress and therefore dominates mask6. No other assignment achieves lower fatal risk or greater progress at the same risk. The five Pareto charters have:

| LOW seats | Exact death probability | Exact count-through-4 probability |
| --- | ---: | ---: |
| (0,3) | 0.000000972694568134 | 0.164893775907 |
| (0,1,3) | 0.00203927150018 | 0.198028588699 |
| (0,2,3) | 0.000989363179299 | 0.185937252451 |
| (1,2,3) | 0.000742865310611 | 0.184619319833 |
| (0,1,2,3) | 0.003926648956945 | 0.219072065243 |

**Proof methodology:** For fatal rank k, each relevant three-seat set is given the exact physically necessary and sufficient local constraints under its nominee certificate and low/high filler. An integer dynamic program counts assignments of three original copies of each rank to remaining 8/8/7/7 seats using `product_s C(remaining slots_s, allocated copies_s)`. Since FOUR reveals four cards, distinct rank-triple deaths cannot co-occur; add all 28 disjoint possibilities. For count-through-4, enumerate all 24 attributed permutations of first-row ranks (1,2,3,4). For each permutation, impose the exact per-seat first-action eligibility/priority constraints in the same physical integer allocator. No unobserved opponent hand is consulted by the actual charter. An independently written first-row original-shuffle simulator checks the leading numerical behavior without forming part of the proof.

**Caution:** This is a restricted first-row Pareto optimum, NOT optimal Count to 10 play. High initial rank4 progress may expend necessary cards, leaving later rounds unwinnable; low fatal risk does not certify victory. No advancement of FOUR H384 based on opening-only results. SIX H638 prospective actual full-game experiment remains independent; FIVE research remains part of primary mandate. The three-player two-card variation is reference only. Holdouts and historical seven-day pilot untouched.

[Reproducible exact integer enumerator](h642_four_color_frontier.py) · [skeptical tests](test_h642_four_color_frontier.py) · [verification workflow](.github/workflows/h642-four-color-frontier.yml).
