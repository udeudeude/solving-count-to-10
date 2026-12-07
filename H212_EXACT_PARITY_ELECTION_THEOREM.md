# H212: exact 30-card theorem for H209's public parity-code election

**2026-12-06; analytical prediction rather than a simulation estimate.** H209's experimental result, correct rank-one claimant in ~99% of initial zero-claim games, can be calculated exactly. The proof accounts for all 27 remaining physical non-one cards (15 even ranks, 12 odd) and all original deal constraints.

## Conditional exact theorem

In a first-round zero-claim H186/H209 world, all three rank-one cards are at three *distinct* outside-charter seats. For FOUR, all three outside seats hold a 1 and there is no hidden-absence identification question. For FIVE and SIX, there are four equally sized outside-charter seats, exactly three holding one rank-one card and one holding none. The identity of the empty seat is equiprobable among those four conditional on zero-claim.

Fix the empty seat (four possibilities). The non-one counts across the four outside seats are k=(size-1,size-1,size-1,size), placed in any order, where size=6 in FIVE or 5 in SIX. The charter seats together have c=6 nonones in FIVE or c=10 in SIX. All 27 non-one physical positions receive 15 even cards and 12 odd cards. Thus the exact weight of a given four-vector of even-card counts e=(e1,e2,e3,e4) is:

```
W(e | empty seat) = C(c, 15 - sum(e)) * PRODUCT_i C(k_i, e_i)
conditional denominator = C(27,15)
```

(Out-of-range binomial coefficients have weight zero.) This is **exact**, not an approximation or a fitted classifier; it integrates the original physical placements. Inside each outside seat H209 displays its correct-preference parity iff at least one such card exists; otherwise it displays the opposite parity. The public decoder selects the first apparent rank-one holder, or first outside seat if none is apparent. The public negative-label decoder guesses only when exactly one seat displays the apparent rank-one-absent parity. Summing those complete integer weights over every parity-count vector yields:

| STANDARD | Active code | Exact correct round-two claimant after zero first claims | Exact missing-label coverage | Exact precision *when* one missing label is issued |
| --- | --- | ---: | ---: | ---: |
| FIVE | holder→even | **99.56076%** | 95.76038% | 99.79582% |
| FIVE | holder→odd | **99.90978%** | 88.88771% | 99.86245% |
| SIX | holder→even | **99.00568%** | 89.34404% | 99.19344% |
| SIX | holder→odd | **99.70338%** | 77.47604% | 99.44136% |

The model predicts H209's separately observed **FIVE 99.62/99.85%, SIX 99.18/99.72%** without fitting anything to those sample outcomes. These are different from exact first-round singleton or complete-game victories, which the parity code does not improve automatically.

The surprising mathematical distinction: for BOTH FIVE and SIX the *holder→odd* orientation has higher **next-claimant accuracy**, although H211 proves its weighted **single-seat bit error** is worse (larger wrong-parity fallbacks). Public group-level decoding is not equivalent to four independent messages! The odd-holder code also issues substantially fewer missing-label guesses. If the objective is a *high-confidence identified absent player*, favor-even issues more; if the objective is the probability of picking a holder, favor-odd is better.

## Stronger exact result: the naive first-positive public decoder is already optimal

**There is no strictly better claimant-selection rule that uses only the same four displayed parity bits, with the same first-round code.** For every one of the 16 *logically possible* four-bit public observations, the small exhaustive original-deal table assigns each of the four possible missing-seat identities its exact physical likelihood weight. The all-negative pattern has **zero physical probability** for FIVE in both orientations and SIX even-holder, so those three models have 15 genuinely feasible observations; SIX odd-holder has all 16 feasible. Selecting the holder who minimizes the posterior probability of being the missing seat is the Bayes-optimal action for selecting any actual holder.

The H209 first-positive holder decoder, including the fallback to the first outside seat if there are no apparent holders, **attains that Bayes optimum in every physically feasible public pattern**, for BOTH FIVE/SIX and BOTH even/odd modes (zero-likelihood patterns are vacuous). This is a computer-assisted finite exact integer certificate (all 16 patterns, 4 candidate actions each), independently verified against the election totals above. Thus a more sophisticated rank-one claimant decoder on these **four parity bits alone** cannot improve success probability. The residual claimant errors require changing the signal, extracting more from the actual discarded rank rather than just parity, or using other history. This does not imply optimal complete-game play.

## Independent reproducibility and mathematical boundaries

- `h212_exact_parity_election_standard.py` enumerates all small even-count vectors for each of four empty-seat positions using exact integer combinatorial weights, validates the denominator **4 × C(27,15) = 69,535,440**.
- `test_h212_exact_parity_election_standard.py` verifies frozen exact rational outputs, reconstructs parity messages from **original physical 30-card deals**, checks claimant maps, and makes a further 12,000 independently seeded original deals per player count as a sampling check. No simulated opponents are visible to a live H209 policy.
- This proof applies to the **single rank-one zero-claim recovery** under H209's preagreed first-round code and its exact decoder. It says nothing about perfect general communication or the optimum final victory rate, and does not make a new strategy champion.

## Ledger of unorthodox hypotheses

- H212-A a counterintuitive reversed parity alphabet can yield better group-level decision accuracy despite worse single-seat bit reliability: **proved**, for both player counts.
- H212-B a signal's precision and its coverage exhibit an unavoidable tradeoff even without statistical noise: **computed exactly** for the two registered codes.
- H212-C maximize a bit's independent recoverability to maximize complete-game success: **not supported**; H209 shows discarded resources have independent value.
- H212-D a better decoder using only the four parity bits can improve first-positive rank-one election: **DISPROVED by complete exact 16-pattern Bayes search**. Decoding the actual full rank values, rather than only their parity, is still a distinct untested hypothesis. Potentially compute deterministic optimal Bayesian decoding via this same tiny exact combinatorial state table.
- H212-E an exact decoder may help ONLY if the full changed-opening posterior also improves actual terminal games: **OPEN (H210 work)**.

FOUR is the logical control case; no THREE-player computation. Existing independently confirmed champions unchanged FOUR H189, FIVE H188, SIX H196.
