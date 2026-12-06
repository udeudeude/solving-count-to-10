# H163: frozen SIX conditional-information study (2026-12-06)

H161 found H155 reserve-crowded improved the physical two-round opening ceiling by eight cases in 800 development deals yet lost ten additional feasible-but-lost games. This does NOT establish an information-theoretic cause. H163 tests a different mechanism directly.

## Prospective design

Two entirely NEW, independent, contiguous original shuffle SIX one-card cohorts: 953600000..953600159 and 954600000..954600159 (160 each). Compare frozen H126 and failed H155 reserve_pair_crowded on the exact same physical deals. Neither H158's independent 4,000-deal holdout nor H161's 800-deal diagnostic seeds are recycled.

For each first-three-round public attributable history, reconstruct every legal assignment of the six residual two-card ranks that would have generated that history under the exact deterministic opening. Correctly weight each world by the number of compatible **original thirty-card labeled deals**, proportional to the product over ranks of 3! divided by the factorials of each initial seat's count of that rank. Count worlds even if exceeding the 10,000-world computational cap; calculate entropy only for at most 10,000, and report exclusions separately. Publicly dead ranks and already-won openings are separate statuses.

**Primary diagnostic:** For each deal where BOTH openings remain physically possible under omniscient last-two-round coordination AND both posterior supports fit the cap, take the difference (H155 minus H126) in the mean of six players' Shannon entropy H(other five residual private pairs | my actual residual pair, public first-three-round history). Report paired sample size, paired mean (bits), 95% approximate confidence halfwidth, and concrete witnesses in both directions. **Secondary:** all jointly measurable prefixes without the oracle-feasibility restriction; public joint posterior entropy; exact weighted expectation of private conditional entropy.

One unorthodox hypothesis is that H155's early card conservation increases private-hand ambiguity even when the opening is physically winnable. The competing hypothesis is that the reserve act actually reveals useful information and *reduces* conditional entropy. Either way, this is observational: two policies change actual public plays and residual ranks, and conditioning on joint feasibility induces selection. Entropy does not equal actual expected victory rate. No new champion is promoted on this study alone.

## Legal-information boundary and verification

The acting six-seat policies use only their own current private hand, target, all earlier attributable public plays and precommitted shared conventions; one card per active player, simultaneous decisions, 30 cards, no post-deal speech or hand reveal. The research auditor may inspect actual residual hands AFTER decisions to select each seat's own observation and compute offline omniscient feasibility; it never supplies a hidden opposing hand to a live decision. An independently computed Shannon chain-rule average of conditional private uncertainty, a check against the original game engine and original prior-mass formula, and deliberate invalid input tests are mandatory. Never reuse the H158 holdout for tuning. The three-player two-distinct-card variant is not a research target here.
