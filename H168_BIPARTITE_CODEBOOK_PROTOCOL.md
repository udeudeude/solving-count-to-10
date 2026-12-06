# H168 preregistered: exact bipartite block-codebook optimization, SIX STANDARD

Registered **2026-12-06**, before inspecting any H168 outcomes. Priority SIX one-card STANDARD; FOUR/FIVE original-engine invariants are separate negative controls. No 3-player two-distinct-card optimization.

## Question
H165 changes only one private-pair entry in each of two seats; 32/102 measurable H126 public states had no profitable unilateral entry change but profitable coordinated *two-entry* change. Can an entire precommitted codebook for TWO players change together, escaping larger coordination traps?

For any fixed attributable public first-three-round history, posterior support and masses are exactly the initial 30-card labeled deal probabilities compatible with the frozen H126 opening (three of each rank, six 5-card seats). The remaining two private cards for seat i are its OWN information set. With the remaining four seats' contingency tables frozen, a team's expected win change from flipping sets X of seat i and Y of seat j is

  G(X,Y) = sum_{x in X} d_x + sum_{y in Y} d_y + sum_{x in X,y in Y} I_xy.

This is **an exact identity**, because one seat can occupy only ONE of its possible private-pair information sets in any deal. All within-seat higher-order interactions vanish. d and I are integer original-deal-mass-weighted differences, not empirical estimates. Enumerating X and optimizing Y by sign of its conditional marginal exactly maximizes this two-seat objective when X is unrestricted.

H168 searches all 15 two-seat pairs. For speed, enumerate the entire smaller active codebook when its size is <=12; otherwise restrict enumerated entries to the 12 highest interaction-potential entries and mark the result **truncated**, never "exact global pair-block". It always includes H165's best two-entry move, ensuring nonnegative gain relative to H165's **exact conditional expected score**, not a promise of nonregression on each actual physical deal. In all cases independently rescore revised public contingency tables over every compatible posterior world.

## Development freeze
- H126: `CorrectedTeamSix(10000,False,2)`.
- H165: frozen `H165JointSix()` source.
- H168: deterministic public pair-block maximizer on H126 codebooks; strict improvement only, H126 on ties.
- Original uniform 30-card deals and original simultaneous engine: `deal(6,Random(seed))`, `play(...,Random(seed+10000000),cards_per_turn=1)`.
- Two disjoint development cohorts: `968600000..968600119` and `969600000..969600119`, 240 total. Only these for development; no retrospective H165-deal tuning.
- Outcomes: actual paired victories, rescue/regression seeds, two-sided paired exact/significance with multiple-testing caution; posterior world counts, total compatible labeled mass, exact H126/H165/H168 scores and strictly improved prefixes, number of unrestricted vs restricted pair searches, total compute time.
- Source skeptics independently verify outcome by `independent_replay`, public per-seat attribution, one card per active player, FOUR 8/8/7/7 and FIVE six-card hands, private-own-pair membership, posterior mass; exhaustive small bipartite Boolean objective comparisons against brute force.
- H168 can be promoted only after sizable developmental advantage and an untouched, precommitted independent original-deal win-rate holdout. Do not promote on conditional payoff alone or on these 240 developmental deals.

## Unorthodox hypothesis ledger
- **H168a (coordination glass ceiling):** allowing several *contingencies* per seat to move jointly unlocks substantially more exact posterior payoff than H165's one-entry pair. Test against H165 score on identical prefixes.
- **H168b (negative prediction):** even if exact conditional payoff rises, real paired victories remain close to H126 because such pivotal public states are rare. Report both measures rather than conflate them.
- **H168c:** if high-dimensional pair blocks (more than 12 entries) cause truncation, report the proportion and pursue branch-and-bound or quadratic integer optimization rather than claim global optimality.
- **Control:** SIX opening is identical to H126 through three rounds. No change in physical opening feasibility is possible from a fourth-round codebook optimization.

Evidence/negative cases to be appended to `RESEARCH_LOG.md`; champion registry unchanged until independent validation.
