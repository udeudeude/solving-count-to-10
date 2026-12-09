# H342 prospective: an arithmetic resonance trap in rotating ownership for FOUR/SIX

**Frozen before source outcomes, 9 December 2026.** No H342 matched cohort has been inspected at freeze time.

## Exact number-theoretic result (independent of actual game wins)

Consider a preagreed public time-and-rank owner `owner(r,target)=(target-1+s*r) mod players`. If the required target increases by exactly one at each consecutive reveal, target at round r is `target0+r`, so `owner(r,target_r)=(target0-1+(1+s)*r) mod players`. The number of *distinct designated seats* visited before the owner cycle repeats is **players / gcd(players,1+s)** (an exact elementary cyclic-group result).

Thus the familiar three-player every-round step **s=+1** has a subtle arithmetic trap when transferred to EVEN-sized teams: for FOUR only **2 of 4** seats can serve as designated claimant along uninterrupted one-target-per-round progress; for SIX only **3 of 6**. FIVE has no such trap because 2 and 5 are coprime. A deliberately counterintuitive *faster* step s=2 for FOUR and s=4 for SIX restores the full 4/6-seat orbit; s=-1 locks the claimant permanently to just ONE seat on this trajectory. This is an exact statement about an idealized +1 progression, **not a proof about actual game success**, which may jump, stall, privately monopolize a rank, or force a target collision when only one card remains.

## Source-registered legal paired experiments

[Full original-deck executable](h342_modular_rotation_standard.py) and [independent skeptic](test_h342_modular_rotation_standard.py). Three legal target-claimant protocols use only public attributed plays, own hand, seat and rank, with no postdeal discussion:

1. **step1:** the natural +1 rotation, `owner=(target-1+round) mod n`.
2. **coprime:** +2 FOUR, +1 FIVE, +4 SIX, restoring a full seat orbit under consecutive +1 progress.
3. **lock:** -1 rotation, deliberately retaining a designated specialist under consecutive +1 progress.

Each uses the same private three-copy monopoly certificate when all target copies survive, the public lone-survivor certificate when exactly two prior target copies have appeared, and a common conservative fallback choosing obsolete or own-designated future cards. It leaves any genuinely forced late-round collisions intact, especially FOUR's two short-hand seats at round seven. **Do not** claim all-round collision freedom.

The frozen comparison is the independently qualified existing original champion for each player count: FOUR legal seven-full-round H262 (not the discarded eight-round record), FIVE H216, SIX H196.

Two **disjoint original physical 600-game development blocks PER count**, starting:
- FOUR: **12441000000**, **12442000000**.
- FIVE: **12451000000**, **12452000000**.
- SIX: **12461000000**, **12462000000**.

Total **3,600 paired physical original deals**, four policies per deal (champion and three frozen challengers). All completed games are independently fully replayed with the true number of rounds. Record separate complete wins, rescues/regressions and exact two-sided paired probabilities per count and mode, not marginal independent tests. In parallel, an independent public-only certificate marks the FIRST round where every physical copy of some still-needed rank is spent or too few round slots remain to count all needed ranks. Register concrete first failure seeds by count, mode, round and cause. The diagnostic is an exact *necessary condition*, not a sufficient characterization of centralized feasibility. Analysis is exploratory; account for testing three alternatives × three counts, do not consume virgin champion confirmation holdouts unless two development blocks individually improve and the familywise-adjusted pooled exact p<0.005.

**Wild hypothesis:** repairing the even-team modular resonance might increase real victories because it spreads urgent claims across previously excluded seats. The contrary, equally plausible hypothesis is that the highly asymmetric locked/partial rotation deliberately specializes players and is BETTER, or that neither makes any difference because rank jumps and private occupancy dominate the idealized arithmetic. Actual paired full-game tests, not group theory, must decide.

This experiment spends 100% of compute on the three prioritized STANDARD variants; none on three-player two-card gameplay. It is new mechanism research, not a reprise of an invalid historic FOUR eight-round result.
