# H557: exact first-round Hall matching ceiling for FOUR/FIVE/SIX (December 11, 2026)

**Status:** exact finite physical-deck enumeration finished locally; independent physical Monte Carlo and brute-force-action crosscheck finished locally. GitHub independent workflow verification remains a separate gate. ONE-CARD STANDARD only: FOUR 8/8/7/7 with seven rounds and two permanently unused cards, FIVE 6 cards/seat, SIX 5 cards/seat. No THREE optimization, no untouched holdouts, no new playable strategy or whole-game victories.

## Surprising result: nearly every six-player deal CAN count 1,2,3,4 in its first simultaneous row if the chooser is omniscient

| Players | Exact omniscient availability of counting ranks 1–4 in row 1 | Uniform-random legal first-row probability | Previously measured H555 risk-mask validation result |
|---|---:|---:|---:|
| FOUR | **30,324,176,252,160 / 31,967,895,960,000 = 94.8582174132%** | 0.29557% | 465 / 3,000 = 15.50% |
| FIVE | **31,881,879,048,000 / 31,967,895,960,000 = 99.7309272024%** | 1.02311% | 321 / 3,000 = 10.70% |
| SIX | **31,963,272,600,000 / 31,967,895,960,000 = 99.9855374905%** | 2.08715% | 320 / 3,000 = 10.67% |

The H555 risk-chart observations were already recorded on its original validation seeds; these numbers are NOT new complete-game tests and the oracle is NOT a legal participant. The comparison is descriptive rather than a same-deal paired trial. Availability is far higher than the rate at which current independent private-hand decisions realize it. Random first-row probability is the exact elementary formula `3^4 * C(18,n-4) / C(30,n)`; it does not borrow the champion's policy.

## Exact if-and-only-if theorem (private-information-prohibited upper bound)

Fix actual private hands `H[s]`, player count `n`, and a desired first-row prefix of `k` ranks, with `1 <= k <= 4`. There exists a simultaneous legal one-card action profile whose public singleton counting sequence includes all ranks `1..k` **if and only if** there is an *injective assignment* `f: {1..k} -> seats` such that:

1. Each designated seat `f(r)` actually holds rank `r`.
2. Every seat not designated by `f` has at least one card with value greater than `k`.

Proof of necessity: every counted rank must be played exactly once and one seat plays only one card; no non-designated player may contribute any of `1..k`, since it would duplicate a target singleton. Sufficiency: assigned seats select their assigned ranks, while every other seat selects one available card greater than `k`. This is a constrained bipartite matching problem with mandatory seats lacking any high filler; both of the independent algorithms agree. This is a **physical-deal existential theorem**, not a legitimate postdeal distributed choice mechanism. The oracle sees all hands only during retrospective evaluation.

**Independent safety corollary:** For n=4,5,6, any first-row profile that counts through rank4 cannot exhaust all three copies of an uncounted future rank in that same row. Four unique rank cards consume four of at most six seats; at most two other cards remain, and counted ranks have no collision. The result is conditional on obtaining the coordinated four-rank play, not a local safety guarantee for any voluntary substitution.

## Complete exact finite-deck atlas

The implementation enumerates each occupancy matrix of the three copies of each relevant rank across the n unequal/equal seat capacities, weighting arrangements by sequential products of `C(remaining seat slots, rank copies placed)`. Denominator for `k` ranks is `C(30,3) C(27,3) ... C(30-3(k-1),3)`. All totals match independently calculated combinatorial denominators. The integer success counts are exact, with no random approximation.

| n | Through 1 | Through 2 | Through 3 | Through 4 |
|---|---:|---:|---:|---:|
| FOUR | 100% | 99.988211% | 99.735559% | **94.858217%** |
| FIVE | 100% | 99.999158% | 99.982197% | **99.730927%** |
| SIX | 100% | **100%** | 99.998952% | **99.985537%** |

Rank4 exact computation covered **155,570 feasible rank-occupancy matrices FOUR, 1,409,100 FIVE, 8,735,680 SIX**. Every matrix is assigned its exact physical multiplicity, not counted equally.

## Independent verification already run locally

- [Exact C++ rank-seat enumerator](h557_exact_first_row_oracle.cpp) independently derives the weighted event totals; inside that program, the first 2,000 occupancy matrices of every n/k additionally use a separately implemented subset-state dynamic matching verifier.
- [Separate Python checker](test_h557_first_row_oracle.py) replays **480 independently enumerated full simultaneous action-profile sets** (40 fresh legal original deals for every n/k) and verifies them against its own memoized rank-seat matcher, plus **60,000 distinct shuffled original deals**, 20,000 per player count. Monte Carlo successes: FOUR **18,999/20,000**, FIVE **19,944/20,000**, SIX **19,997/20,000**, consistent with the exact results and six-standard-error fixed sanity checks.
- Every independently generated deal checks all thirty physical cards and seat sizes. These offline oracles may inspect whole original hands; no live policy ever receives any opponent's cards.

Physical rare-failure witnesses reproduced on fresh seeds:
- FOUR **20412800012**: all copies of ranks 1–4 lie in seats 0,1,2, leaving seat 3 unable to count any of them (a Hall matching obstruction).
- FIVE **20412900371**: rank1 only at seat2, ranks3/4 only at seats2/4, forcing both 3 and4 onto seat4, impossible.
- SIX **20413012300**: all copies of the first four ranks occupy only seats2/3/5, three players for four simultaneous distinct ranks, impossible.

## Research interpretation and limits

**Proof:** The Hall-style criterion, exact probabilities and rank4 in-row extinction corollary.

**Observation:** Existing H555 risk protocols count through four in only around 10–16% of tested physical openings. SIX's omniscient opportunity is 99.9855%, so lack of physical rank availability is almost never the immediate obstacle.

**Unproven hypothesis:** Distributed *contention resolution* for which seat supplies each consecutive target is the main source of first-round headroom, and a newly agreed noncommunicating private-hand protocol might exploit it without compromising subsequent rounds. Training against this offline teacher risks learning forbidden hidden-information decisions; the ONLY permissible implementation uses a mapping of one's own cards, seat, target, and public attributable histories. Future test must preregister a full policy, include a correct changed-policy-conditioned posterior and compare actual whole-game wins on fresh matched deals per count. Independent untouched championship holdouts only after dev criteria; do not treat any oracle rate as wins or a promoted champion.

The qualified whole-game champions remain FOUR H384, FIVE H398, SIX H196. The December 2–8 pilot remains evaluated against results achieved during that pilot, not this new offline oracle.
