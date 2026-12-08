# H280 preregistered: exact integer-program schedule feasibility for all primary variants

Registered December 8, 2026 **after** H279's 480/480 physically winnable source games and after an **exploratory local** feasibility prototype found exact schedules for another 160 constructed/rank-clustered deals per FOUR/FIVE/SIX (480 total), including sorted and concentrated configurations. Do not represent those exploratory 480 as untouched evidence.

## Question

Is every possible original STANDARD 30-card allocation physically winnable with a centralized hindsight scheduler, even though no-talk decentralized players currently win only some? H279 provides 480 constructive witnesses across random original 4/5/6 deals; H280 probes the stronger **universal physical winnability conjecture** with a mathematically exact 0/1 integer feasibility formulation and deliberately adversarial physical allocations.

## Feasibility formulation

For player-owned physical card instance c and round t, binary x[c,t] chooses the playing round. Each original card is assigned exactly one round and each active seat plays exactly one card each round (FOUR has 8,8,7,7 with short seats inactive in round 8; FIVE six rounds; SIX five rounds). For rank v and round t, binary w[v,t] selects one round in which rank v is claimed uniquely: sum_t w[v,t]=1, sum_{c:rank v} x[c,t] >= w[v,t], and sum_{c:rank v} x[c,t] + 2w[v,t] <= 3. When w=1, those force exactly one v at t; when w=0, all 0..3 exposures allowed. Require each rank's selected time to be nondecreasing in v, equivalently cumulative prefix times of v not later than v+1.

These conditions are **necessary and sufficient** for some complete physical simultaneous one-card schedule to count 1 through 10: any real winning trace picks each counted rank's first counting round and satisfies the linear constraints; conversely the selected nondecreasing singleton times ensure the game advances to 11 by the end, potentially earlier. Integer optimization itself does not supply a decentralized protocol: all cards are inputs to the retrospective solver. Every feasible solver output is verified again through game.play and independent_replay, with full original ownership maintained.

## Prospective experiment

Fresh ORIGINAL uniform deal seeds for independent blocks: FOUR1991400000/1992400000, FIVE1991500000/1992500000, SIX1991600000/1992600000, **100 independent original games per block**, 600 combined. Additional newly seeded adversarial physical allocations (not uniform original shuffles): per count 60 rotated rank-grouped decks and 60 independently generated concentrated assignments. ALL 4/5/6 only, 360 further challenges. Each valid unschedulable result would falsify universal conjecture (investigate numerical tolerance and independent crosscheck before claiming a proof); a found feasible solution proves only that specific deal winnable. All-success results can never prove universal conjecture. Require independent physical schedule validation, exact original deck distribution and sizes. Report source seed, solver status, failure examples, witness schedules; do not promote any LIVE strategy from hindsight schedules.

SciPy mixed-integer solver is a practical exact-integer model rather than a formally verified UNSAT proof-producing system. Any solver-reported infeasibility must be independently scrutinized. A mathematical universal proof or counterexample remains the bigger prize.
