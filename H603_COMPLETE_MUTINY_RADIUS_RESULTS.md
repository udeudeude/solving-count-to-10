# H603: a complete penultimate-row mutiny never rescues the 57 frozen champion failures

**December 12, 2026. Post-hoc observation, not a preregistered finding.** This is an exact new radius-conditioned analysis of H597's already frozen and independently verified 57 original FOUR/FIVE/SIX penultimate failure cases. No new games are sampled, no hand is exposed to a playing policy, and no general population rate is inferred. [Literal computed per-case and pooled arithmetic](H603_CAPTURED_RADIAL_RESCUE_CENSUS.json) · [standalone reproducible source](h603_radial_mutiny_census.py) · [unit tests](test_h603_radial_mutiny_census.py).

## Strong, unexpected empirical pattern

For each physically possible penultimate complete row, count how many *individual players' cards* differ from the champion's doomed penultimate row; then ask whether a fully informed final round could win. The maximum possible distance is the number of players who actually have a distinct alternative. **Across all 57 selected original games, not one of the 75 physically possible maximally different penultimate rows can win.** Yet 346 of the 1,840 total physically possible rows can win.

| Number of players | Champion defeats analyzed | Winning after exactly one player changes | Winning after every changeable player changes |
| --- | ---: | ---: | ---: |
| FOUR | 12 | **21 / 59** (35.6%) | **0 / 30** |
| FIVE | 15 | **18 / 70** (25.7%) | **0 / 15** |
| SIX | 30 | **32 / 152** (21.1%) | **0 / 30** |
| **All selected cases** | **57** | **71 / 281** (25.3%) | **0 / 75** |

These are conditional *uniform candidate joint-row* fractions from selected known-losing prefixes. They are **not chances of success for a legal hidden-hand team**, nor independent Bernoulli observations.

## Complete pooled radial profile

| Seats whose choice changes | All physically legal rows | Rows allowing victory | Conditional fraction |
| ---: | ---: | ---: | ---: |
| 0 | 57 | 0 | 0% |
| 1 | 281 | 71 | 25.3% |
| 2 | 557 | 128 | 23.0% |
| 3 | 560 | 102 | 18.2% |
| 4 | 297 | 40 | 13.5% |
| 5 | 79 | 5 | 6.3% |
| 6 | 9 | 0 | 0% |

The radial table pools different counts and geometries, so denominators change with the number of seats and their available alternative cards. It should not be fitted as a causal curve in which independently changing another actor necessarily harms a particular game. In FOUR, rows changing exactly **two** seats have the highest observed success share, 45/109 (41.3%); the one-seat share is 21/59 (35.6%). In FIVE and SIX, the highest aggregate fraction is at exactly one changed seat. The famous H597 SIX seed20589360029 still requires *three* changes, so any policy strictly limiting coordinated changes to one or two is mathematically insufficient for its fixed prefix.

## Skeptical checks and implications

The H597 original enumeration independently checked all physical one-card penultimate and final rows; H598 separately reproduced all 57 certificates without importing H597's solver ([original pass](https://github.com/udeudeude/solving-count-to-10/actions/runs/49027772439), [independent mirror pass](https://github.com/udeudeude/solving-count-to-10/actions/runs/49028011968)). H603 independently re-sums every archived per-distance denominator/numerator, reproducing 296/93 FOUR, 400/67 FIVE, and 1,144/186 SIX, and uses independent binomial coefficient checks of all binary residual-action five-/six-player distance histograms. Its new dedicated remote verification must be checked before claiming that workflow passed.

There is **no theorem** that maximally different rows must fail: the observed 0/75 is contingent on these deliberately selected losing champion prefixes. The result suggests a design target: find *small, coordinated, precisely chosen* changes rather than wholesale inversion of a champion's action vector. This is a hypothesis to test prospectively with actual private-hand policies, not a license to use the postgame winning rows.

H602's separate preregistered graph analysis measures the **adjacency and isolation** of these same actual winning joint rows, which minimum Hamming correction radius and H600's total winning volume cannot reveal. That experiment will distinguish fragility under one-seat errors from merely counting total simultaneous interventions. FOUR H384, FIVE H398, SIX H196 remain legal champions, untouched championship holdouts are preserved, and the historical December 2–8 seven-day pilot is not rescored.
