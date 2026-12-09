# H335 prospective public-card feature ablation (FOUR/FIVE/SIX)

**Registered before any cohort output.** 9 December 2026.

## Hypothesis

An intentionally counterintuitive cross-variant falsifier: the H333 public-card learner has *more* input data than the simple target-seat learner, but its finite trained codebook might actually **reduce** real held-out selection accuracy for FOUR. FIVE/SIX previously showed much larger public-card gains than seat-only. Test this with larger **independent original 30-card physical deals**, conditional on exactly three available current-target copies after the first one-card round. This is a local target-claim measurement, not a complete-game win claim.

## Protocol

[Single reproducible source](h335_independent_elector_crosscount.py) runs the untouched H333 frozen training seeds (20,000 disjoint original deals/count). It uses fresh **30,000-deal validation blocks per count**, starts FOUR **5535000000, 5536000000**, FIVE **5536000000, 5537000000**, SIX **5537000000, 5538000000**. **Correction required:** the formula in source is the authoritative set of starts: `5531000000 + players*1000000` and `5532000000 + players*1000000`; the literal values above should not be used until they match source. Source is the frozen protocol. The actually computed starts are FOUR **5535000000/5536000000**, FIVE **5536000000/5537000000**, SIX **5537000000/5538000000**, all disjoint from the training/test seeds and from each other within a player count.

For each frozen original physical deal, all candidate electors see the **same public first-round attributable moves**, the same true (offline only) target occupancy, and the same frozen numeric table. Evaluate three legal choices: fixed cyclic seat, H333 seat-only target prior, and H333 target+public-first-card learner. All apply their own-hand full-three private monopoly certificate. Record paired rescues/regressions for **public-card vs seat-only** (primary challenge), plus each vs fixed, and two-sided paired binomial probabilities. Score private hidden occupancy OFFLINE only; no live chooser reads another player's hand. Use two disjoint original physical 30,000-deal blocks per count. Total fresh validation 180,000 original deals. Training is not counted as validation.

## Statistical interpretation

Primary objective: see if the FOUR public feature truly underperforms the simpler seat prior on new deals, and contrast with FIVE/SIX. No midstream changes to learner or seeds, no post-hoc switching; report both blocks and pooled effects with denominators and confidence intervals. Two-sided exact-binomial (numerically evaluated) test for paired discordants; simple familywise three-count adjustment if making a general crosscount claim.

Never treat more potential claimants as actual complete-game victories. The user-confirmed FOUR legal horizon is seven rounds, but all these tests involve only the first simultaneous round and are unchanged by the horizon correction.
