# H214 preregistered: which supposedly safe card should a nonclaimant throw away?

**Frozen BEFORE inspecting H214 outcomes (7 December 2026).** H209–H213 established a serious cost to spending cards deliberately on rank-one communication. H214 asks a more basic counterintuitive question: when rank one is being coordinated, should a nonclaimant discard a *locally duplicated* future rank, which preserves an immediately guaranteed private copy, or a *singleton* future rank, which leaves both other copies outside their own hand? These are not equivalent distributions of future ownership. Also test a preassigned seat-dependent rank-diversification rule against the usual locally chosen collateral.

## Predeal, decentralized policies

All players use the unchanged original **one-card-at-a-time simultaneous** source engine, physical rank multiset 3 copies each 1..10. FOUR deals 8/8/7/7, FIVE 6 each, SIX 5 each. Every first-round rank-one claimant remains exactly the one chosen by H202, and all later actions follow the unchanged H202 policy. Only FIRST-round NONONE collateral choices can change. No opponents' unplayed cards or speech; public attributable plays allowed, other cards remain private. All alternatives are deterministic functions of own hand, publicly known seat and count.

1. **fixed**: unchanged H202 baseline.
2. **duplicate_low**: among own nonone ranks held at least twice, discard smallest rank; else H202.
3. **duplicate_high**: among own nonone ranks held at least twice, discard largest rank; else H202.
4. **singleton_low**: among own nonone ranks held exactly once, discard smallest rank; else H202.
5. **singleton_high**: among own nonone ranks held exactly once, discard largest rank; else H202.
6. **seat_diversity**: choose own nonone rank nearest precommitted offset anchor 2+((seat*7+players)%9) on cyclic ranks 2..10, intended to desynchronize collateral collisions without any secret message.

These rules are exploratory, *not* the H189/H188/H196 champions and not Bayesian-terminal compatible after their openings change. No new champion may be claimed from these experiments.

## Frozen paired original-deal experiment

Two disjoint 1,000-deal seed blocks PER player count, total 6,000 physical games and 36,000 six-arm comparisons:
- FOUR: 1311400000 and 1312400000.
- FIVE: 1311500000 and 1312500000.
- SIX: 1311600000 and 1312600000.

Primary: exact **offline omniscient** physical possibility of completing the remaining two rounds after opening, on the same deals. Secondary: actual complete-game victories using each altered opening's **naive H202 continuation** (NOT champion comparison); future-rank depletion; how often each intervention happens; first-round collision count; witnesses of both gains and losses. Apply exact matched sign tests to rescues/regressions. Require both independent blocks in the same direction plus multiplicity-adjusted p<0.01/5 before treating a challenger as more than exploratory. Do not infer global optimality or deploy under H189 without a new, correct initial-physical-deal Bayesian posterior. Preserve and report negatives. Original source replay, legal move, equal/unequal hand size, no private leak, invariant claimant sets, reproducible seeds and count-specific tests are mandatory.

## Unorthodox ledger

- **H214-A**: A locally singleton discard can **outperform** a duplicated discard on *global* physical feasibility, despite forfeiting the owner's last local copy. This is a deliberately counterintuitive information-distribution hypothesis.
- **H214-B**: Deliberately staggered discard ranks among seats may protect shared future ranks better than conservative independent discard rules.
- **H214-C**: The best direction may reverse between FOUR and SIX because each has a different number of turns and different hand capacities.
- **H214-D**: A rule may look excellent on naive complete games but sacrifice the mathematical possibility of victory, or vice versa; outcomes must not be conflated.

Do not allocate any computation to the secondary THREE variant in this experiment. Confirmed real-game champions before H214: FOUR H189; FIVE H188; SIX H196, fourteen historically independently confirmed promotions. The seven-day pilot is judged by verified insights and actual-game gains, not job counts.
