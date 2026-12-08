# H258 exact slot-allocation conservation and policy-conditioned caution

8 December 2026. [Independent weighted proof and source](h258_slot_bias_census.py) | [skeptical tests](test_h258_slot_bias_census.py) | [offline physically valid original-game diagnostic](.github/workflows/h258-slot-bias.yml).

An apparently helpful public claimant election can **redistribute who wins without increasing expected wins**, even under a uniform random physical allocation. This provides an exact control for interpreting H257, whose actual source histories are *not* uniformly distributed physical slots.

## Exact artificial uniform-slot model

Condition on exactly two tens among the remaining penultimate-round card slots, but **deliberately do not** condition on actual champion public history. Every unordered pair of residual physical slots is equally likely, and the public claimant lottery is independent.

| STANDARD | Residual slots | Physical two-ten placements | H257 predeal subset rule | Mean terminal win probability over uniform slots |
|---|---|---:|---|---:|
| FOUR | 2,2,1,1 | 15 | one of the two long seats | **10/15 = 2/3** |
| FIVE | 2,2,2,2,2 | 45 | two of five seats | **29/45** |
| SIX | 2,2,2,2,2,2 | 66 | three of six seats | **42/66 = 7/11** |

**FOUR conservation law, exact:** With two surviving tens uniformly placed among six physical slots, choosing **zero** optional long-seat claimants yields **10/15**, and choosing exactly **one** of the two long seats yields ALSO **10/15**. Electing both produces **2/15**. Derivation for 1-of-2: two double-in-long placements always succeed (weight2), two long singleton holders succeed (physical slot weight4), and a short+long pair succeeds with probability 1/2 (physical slot weight8); the two compulsory short-ten slots necessarily fail (weight1). So expected successes = 2+4+8/2=10, out of 15. For the defer-both rule: 2+8=10. The lottery swaps wins between the long+long and long+short states without changing the uniform prior mean.

**FIVE/SIX formula:** For n seats each holding two cards, choose k of n to play a singleton ten. In a double-holder allocation the owner necessarily plays ten and wins. There are n such physical pairs. In split holder allocations there are 4*C(n,2) pairs; the lottery separates the holders with probability `2*k*(n-k)/(n*(n-1))`. The unconditional mean is `[n+4*k*(n-k)]/[n*(2*n-1)]`. At (n,k)=(5,2),(6,3), this gives 29/45 and 7/11.

The source enumerates each distinct physical pair and actual public subset. The **independent skeptic** instead enumerates rank-count allocations weighted by combinations of slots and recomputes success. These exact fractions agree. No strategies are evaluated through a hidden-hand oracle.

## What this DOES NOT prove

H257's prospective actual-game trigger includes a **policy-conditioned attributed public history**. Surviving tens are not automatically uniformly located in slots. The slot model cannot predict H257's actual win rate against H220/H216/H196. [H258 offline audit](h258_slot_bias_census.py) reconstructs after the game ONLY which four-player residual allocation class occurred, how the champion fared and how the independent lottery fared in each class, without revealing any opponent's hand during any decision.

The key test is explanatory: whether H257's observed four-player losses concentrate in short+long states that the incumbent already handles. This is not a new contender, and these reused frozen H257 seeds cannot serve as an independent holdout or prove a new champion. Unusual hypothesis: **conditioning on public actions can overwhelm a minimax advantage that appears rigorous without that conditioning**.
