# H604: Independent elite-row recombination can destroy a guaranteed win

**December 12, 2026.** New mathematical theorem and exact original FOUR/FIVE/SIX deductions from independently passed H602 results. The separately preregistered new H604 full-row re-enumeration remains subject to its own workflow and is NOT counted as verified until the jobs finish.

## The thesis

Suppose we possess a collection of **only successful** simultaneous decisions from a fixed, fully known endgame. Each seat independently selects its own action according to the frequency of that action among the successful decisions, without coordinating which successful decision it is imitating. Does an entire team assembled this way necessarily succeed?

**No.** The independent choices can systematically destroy the correlations on which success depends. This is the same problem as recombining mutually dependent beneficial genes or independently training components on a dataset of successful ensembles. In a particularly stark *actual original SIX-player Count to 10* position, **seven out of eight such recombined teams fail even though the source teams always won**.

The hindsight computation is not a playable private-hand protocol. Opponent cards are known only to the analytical oracle.

## Exact finite product-support theorem

Let `W` be a nonempty set of successful action tuples `(w_1,...,w_n)`. Define `c_i(a)` as the number of tuples in `W` whose seat `i` action equals `a`. Each seat independently samples uniformly from `W` and copies its own coordinate, producing an uncoordinated tuple `X`.

Then the **exact** success probability, without sampling error, is

\[
 \mathbb{P}(X\in W)= \frac{1}{|W|^n}\sum_{w\in W}\prod_{i=1}^n c_i(w_i).
\]

Let `S_i` be the set of actions appearing at seat `i` in `W`. The product distribution gives positive probability to *every* tuple in the Cartesian product `S_1 x ... x S_n`. Because `W` is a subset of that product, **success probability is one if and only if `W = S_1 x ... x S_n`**.

A Cartesian product of nonempty sets is connected by edges that change one seat's action at a time. Therefore a disconnected successful-action graph is an immediately checkable **certificate of positive recombination failure**, without even computing its probabilities. The converse is not generally true: connected winning sets need not be products.

### Stronger exact two-word theorem

If `W` contains exactly two successful tuples that differ in `d` seats, each of those seats chooses independently between its two observed successful actions with probability one-half. The other seats have fixed actions. All `2^d` recombinations are equally likely, but exactly the two original tuples win, so

\[
 \mathbb{P}(X\in W) = 2^{1-d}.
\]

For `d>=2`, the existence of two complete successful plans does NOT suffice to assemble a successful plan from their components.

## Independently verified original physical witnesses

H602's [four-job original-game verification SUCCESS](https://github.com/udeudeude/solving-count-to-10/actions/runs/49039389691) independently reconstructed original deals, checked the full champion trace, enumerated all penultimate choices and all last-row completions, and replayed real winners. The complete results and per-case seat constraints were captured verbatim in [H602_CAPTURED_VERIFIED_WINNING_BASIN_TOPOLOGY.json](H602_CAPTURED_VERIFIED_WINNING_BASIN_TOPOLOGY.json).

| Original variant/seed | Available penultimate joint rows | Successful rows | Seats on which the two winners differ | Independent recombination succeeds | Fails |
| --- | ---: | ---: | ---: | ---: | ---: |
| FIVE `20589350024` | 16 | 2 | 3 | **1/4** | **3/4** |
| SIX `20589360071` | 64 | 2 | 3 | **1/4** | **3/4** |
| SIX `20589360092` | 16 | 2 | **4** | **1/8** | **7/8** |
| SIX `20589360119` | 64 | 2 | 2 | **1/2** | **1/2** |

These probabilities are **exact properties of the two fully successful hypothetical joint plans**, not randomized estimates or private-strategy win rates.

For SIX `20589360092`, H602 independently found 16 legal penultimate joint rows, exactly 2 successful, zero adjacent successful pairs and **no nontrivial seat fixed across the successful rows**. Four seats have exactly two distinct card choices; their two winning tuples differ at all four. Under the **precisely specified equal-frequency independent imitation procedure**, recombination has exactly 1/8 success probability. An arbitrarily chosen independent deterministic action combination is a different procedure and could select one winning team; no broader optimality bound is claimed. The other 7/8 independently assembled combinations have no possible full-information winning final row.

As a coarser cross-case exact bound, H602 found the winning graph disconnected in at least FOUR 8/12, FIVE 7/15 and SIX 27/30 selected cases, totaling **42/57** original first-fatal champion positions where independent recombination has strictly positive failure probability. These are not representative randomly selected deals.

## More extreme synthetic majority trap

Three distinct *successful* binary-three-seat teams are `100`, `010`, and `001`. Each seat independently prefers `0` in two of the three successes. Every seat therefore picks the strict majority action `0`; the resulting unanimous **`000` is a failure**. Independent frequency-weighted recombination succeeds exactly `4/9`.

An independently implemented local exhaustive oracle checked all 255 nonempty winner subsets of the three-seat binary cube against the fractional formula; every synthetic case agreed. This is a **general mathematical possibility**, not yet an identified physical original Count to 10 majority-vote failure. Whether all independently modal actions can assemble to a losing original physical row is precisely the new H604 empirical question, registered [before computation](H604_FROZEN_WINNING_RECOMBINATION_PARADOX.md).

## Distinctions and planned verification

- **Proof:** The finite product-support theorem and exact two-word formula require no stochastic simulation.
- **Verified original exact inference:** The four original physical seed-specific fractions above follow logically from the independently verified H602 per-case successful-row counts, number of binary movable seats and number of fixed successful actions. The 42/57 lower bound follows from verified graph disconnectedness.
- **Pending independent H604 job:** [Original FOUR/FIVE/SIX re-enumeration and skeptical controls](https://github.com/udeudeude/solving-count-to-10/actions/runs/49045318121) will separately compute exact fractions and modal results for every H597 frozen case; do not claim these pending results prematurely.
- **Unproven intervention hypothesis:** Explicit public-history-conditioned coordination codes could protect correlations when private cards differ; any legal strategy must use only seat, own cards and publicly attributable plays. No change to FOUR H384, FIVE H398 or SIX H196, no championship holdout consumption, no THREE variant optimization and no Dec2-8 pilot revision.
