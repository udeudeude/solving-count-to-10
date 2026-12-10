# H376 exact information and nomination-control identities

**2026-12-10, mathematical facts independent of outcome sampling.** This document is a proof about the original 30 physical slots and deterministic public ownership charts. It is NOT a result about the posterior conditioned on a rank being *chosen* by a player using an informative policy.

## Prior allocation lemma

Choose a specific rank card among the deck's three cards of that rank. Condition only on its landing in a seat of original hand size `h`. Given a uniform shuffle, the other two copies occupy a uniformly sampled 2-subset of the other 29 slots. The seat has `h-1` of those slots; a different seat of original hand size `g` has `g`.

Therefore the seen seat expects exactly `2(h-1)/29` further copies, and the other seat expects `2g/29`. Probability of one or more additional copies is `1 - C(30-h,2)/C(29,2)` for the seen seat, and `1 - C(29-g,2)/C(29,2)` for an unseen seat. Since `C(29,2)=406`, the exact percentages are:

| Original STANDARD seating | Seen seat: >=1 more copy | Other seat: >=1 copy |
|---|---:|---:|
| FOUR, seen 8-card seat, other 8-card seat | 175/406 = 43.10% | 196/406 = 48.28% |
| FOUR, seen 8-card seat, other 7-card seat | 175/406 = 43.10% | 175/406 = 43.10% |
| FOUR, seen 7-card seat, other 8-card seat | 153/406 = 37.68% | 196/406 = 48.28% |
| FOUR, seen 7-card seat, other 7-card seat | 153/406 = 37.68% | 175/406 = 43.10% |
| FIVE, both 6-card seats | 130/406 = 32.02% | 153/406 = 37.68% |
| SIX, both 5-card seats | 106/406 = 26.11% | 130/406 = 32.02% |

In each allowed seating configuration `h-1 <= g`, so knowing a particular physical rank card started at one seat is **not positive evidence** that the seat retained another copy relative to any *specific other seat*. This is a valid hypergeometric prior result, NOT a claim that a publicly *chosen* rank is negatively predictive after conditioning on past policy choices and target values. Those conditioning variables can change and even reverse the result.

## Exact null-control theorem for reversed cyclic rotation

The H376 `cyclic` owner at public round `t` is `(rank-1+t) mod players`, while `inverse` is `(rank-1-t) mod players`. They are identical for every rank exactly when `players` divides `2t`.

- FOUR terminal begins at `t=6`, and FOUR has only ONE remaining full round; `4 | 12`. The modes are *pointwise identical legal policies for every original deal*, not merely empirically similar. Both leave two long-seat cards unplayed.
- SIX terminal begins at `t=3`, `6 | 6`, so the first terminal-round nominations are identical. At `t=4`, the chart formulas differ, but every seat has exactly ONE card left and thus cannot choose between them. The complete playable policies remain pointwise identical for every original deal.
- FIVE terminal begins at `t=4`, `5` does not divide `8`; its first terminal round can diverge. At `t=5`, `5 | 10`, so the individual owner maps agree again, although public histories may already differ.

Because all other H376 decision rules, including target monopoly override and fallback, are held fixed, BOTH FOUR's and SIX's entire complete traces are provably identical between cyclic and inverse. SIX's final chart difference is observationally irrelevant because its last cards are compulsory. These are useful falsifiable zero-effect internal controls. The source skeptical tests and paired physical source games independently check the actual engine; the algebra is exact without sampling.

## What must not be inferred

A different chart can change a rank's nominee without guaranteeing that nominee actually holds the card; therefore rank-to-seat mapping cannot guarantee successful counting. The offline omniscient late-round feasibility oracle must not enter live decisions. H376 separates observational heuristics from empirical outcomes in [its preregistered charter](H376_FROZEN_PUBLIC_ATTRIBUTION_TERMINAL.md).


## Exact counterexample: policy selection reverses the naive evidence

A preagreed, entirely legal own-hand rule can say: when rank `r` is an option, play `r` *only if you currently hold two or more copies of `r`*, otherwise play a different available rank. Conditional on observing this seat play `r` under that rule (and before any rival same-round play), the actor **certainly retains at least one `r`**. The conditional probability is 100%, not the unconditional original-allocation prior's 26.11% for SIX. This pointwise counterexample proves that observing a *choice* is not equivalent to merely knowing a randomly specified physical rank card was initially allocated there. It does not say H375/H376 use this exact two-copy-only rule, or that `favor_seen` is optimal. It identifies the selection-bias problem that H376 empirically probes. The same distinction applies to any private monopoly certificate whose activation can be partly inferred from a publicly attributed play.


## The late-game illusion of two decision rounds

The legal original STANDARD deck determines remaining hand sizes after the frozen opening:

| Players | At terminal cut | Next row | Final row |
|---|---|---|---|
| FOUR | 2/2/1/1 after round 6 | One last full row, the first two seats choose | No eighth row; two unplayed |
| FIVE | 2 cards at every seat after round 4 | Each seat chooses one | Each seat forced to play its last card |
| SIX | 2 cards at every seat after round 3 | Each seat chooses one | Each seat forced to play its last card |

Consequently in FIVE and SIX the purported *two-round terminal policy* actually has only **one discretionary simultaneous card choice per player**; all actions in the final row are compulsory. Any modified code affecting only final-row choices has exactly zero effect, independent of deck and prior policy. This provides a strategy-design simplification: optimized terminal instruction tables need only control the first of the final two rounds, although optimization must account for BOTH rounds' targets and collisions. In FOUR only long-hand seats retain a card choice for the last full row. Source H376 independently observed zero trace changes for cyclic vs inverse in both FOUR and SIX across 600 original games per count, matching this pointwise mathematical theorem.
