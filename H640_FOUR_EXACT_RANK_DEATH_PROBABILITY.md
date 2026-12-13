# H640 exact probability of irreversible first-row future-rank death in FOUR

December 13, 2026. **NEW EXACT result, not a strategy success rate.** H639 discovered that H637's alternating seat low/high filler has physically feasible but very rare opening triple-rank deaths. H640 counts their **exact probabilities over every original physical 30-card FOUR deal**, retaining three copies of each rank and unequal 8/8/7/7 hand capacities. FOUR plays seven full simultaneous four-seat rounds; eighth cards never played.

## Exact probability of exhausting all three copies of some rank 4..10 in first row

| First-row filler rule | Exact probability | Expected events per 24,000 original deals | H637 empirical 24,000 deals |
| --- | ---: | ---: | ---: |
| LOW all seats | 0.00392664895694 | 94.2396 | 92 |
| HIGH all seats | 0.00392664895694 | 94.2396 | 99 |
| ALTERNATING even LOW/odd HIGH | **0.000001098144022741** | **0.02636** | **0** |

Thus alternating reduces the exact marginal first-row rank4..10 death risk by approximately **3575.7-fold** compared with uniform LOW/HIGH, under the **specific fixed H637 predeal rank1..3 charters**. Its risk is **not zero**: H639 constructs a valid rank5 triple-death original deal. The probability of observing zero deaths in 24,000 independently shuffled games at the exact alternating rate is approximately 97.4%, fully explaining H637's observed zero without claiming an impossible event.

## Proof and arithmetic

For each rank k=4..10 and each set T of three FOUR seats, derive necessary and sufficient local private rank-count constraints under the deterministic H637 first-row policy: selected players hold exactly one k, cannot privately claim ranks1..3 with nominated singleton/multiple-card certificates, and have no lower fallback card if LOW or higher if HIGH. Enumerate every distribution of rank r's three physical copies across the four initial hands (20 possibilities per rank). Integer dynamic programming tracks remaining 8/8/7/7 seat capacities, weighting each rank allocation a by the number of ways to allocate its three indistinguishable rank labels to remaining distinguishable original seat slots, product_s C(remaining_s,a_s).

The exact denominator is **4,386,797,336,285,844,480,000,000 = 30! / (3!)^10** rank labelings to 30 distinguishable original deal slots. A separate unrestricted all-rank dynamic program reconstructs this integer denominator exactly. Each triple-fatal event (k,T) is disjoint from every other: four simultaneous plays cannot contain two distinct triple ranks. Summing the feasible pattern weights yields the exact numerators:

- LOW and HIGH: **17,225,413,184,855,715,840,000** each (8/28 feasible patterns).
- ALTERNATING: **4,817,335,273,820,160,000** (7/28 feasible patterns).

H639's independent feasibility witness DP agrees pointwise on existence of every one of the 84 specified future rank/three-seat pattern events; H640's physical slot weighted DP additionally computes their exact probabilities. Independently captured first-row frequencies 92 and 99 of 24,000 fall near the exact 94.24 expectation; zero alternating deaths also accords with its 0.026 expectation.

## Interpretation

This is an exact **first-row irreversible-loss risk** theorem for a restricted opening family, not an optimum over all legal charters or a complete-game improvement. The first-row triple-death event is sufficient for total game defeat, not necessary. Alternating FOUR also had substantially worse first-row count through rank4 (H637: 1,351 vs LOW 5,295 of 24,000). It may therefore decrease actual wins despite greatly reducing fatal rank depletion. Do not promote a FOUR champion without actual whole-game results.

Reproduce: [exact source](h640_four_exact_extinction_probability.py), [independent integer tests](test_h640_four_exact_extinction_probability.py), [workflow](.github/workflows/h640-four-exact-death.yml). Preserve qualified champions FOUR H384, FIVE H398, SIX H196, virgin championship holdouts, immutable December 2–8 pilot and secondary THREE two-card research.
