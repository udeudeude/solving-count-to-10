# H250 FROZEN: distributed authenticated one-sided pulse, FOUR/FIVE/SIX

**Registered 2026-12-07 before H250 natural physical results.**

## Idea: use all attributed voices, not a fixed appointed sender

H249's fixed sender produced an authenticated positive pulse in only 6/800 SIX games, even though rank-1 messages need just one obsolete rank. What if every eligible player can broadcast the same *private certificate*, and public attribution identifies **which** player has the current target? This is a distributed OR channel (an information-theory counterpoint to expensive bit-or-erasure channels). It may increase useful positive information but also alter multiple plays at once and suppress needed target advancement.

At round index 1, only if the opening has uniquely counted ranks 1 and 2 and current target t>=3, all active players use one of two separately evaluated pre-agreed conventions:

1. **Full multicast**: privately hold t AND rank 1 -> play rank 1; otherwise follow the incumbent, except suppress an otherwise played rank 1 with another obsolete rank if possible or smallest non-1 card otherwise. The visible 1 certifies that named seat retains t.
2. **Passive multicast (counterintuitive)**: never force an eligible sender away from its incumbent choice. Merely suppress false-positive incumbent 1s from players lacking t. Thus only a true holder whose incumbent already chose 1 emits the public certificate. This may offer far less information but avoids delaying any eligible actor's incumbent progress.

**Mathematical zero-error theorem:** In both modes, every publicly observed 1 authenticates that named actor held the current public target t when selecting the action. Proof: for ineligible hands, both protocols explicitly replace any incumbent 1; their replacement differs from 1 because a residual hand has at least 4 cards but there are at most 2 remaining copies of rank 1 after the opening. For eligible hands, the signal is permitted. The upper bound of two emitters follows from the same residual multiplicity. These statements concern the *proposed* r1 signaling action and no other rounds. They are not pointwise safety theorems for victory.

## Exact policy-blind reference

Conditional on first 1 and 2 physically uniquely counted, take N residual slots and exactly 2 rank-1 tokens, k residual target-rank tokens for k=1,2,3. Place the tokens uniformly in disjoint slots, with FOUR residual lengths 7/7/6/6, FIVE 5x5, SIX 4x6. Exhaustively enumerate C(N,2)*C(N-2,k) physical rank-token slot assignments and measure how many seats have BOTH rank1 and rank t. Independent inclusion/exclusion verifies fixed-seat marginals. This reference is **NOT** the champion-conditioned original-deal posterior; rank-t remaining multiplicity is unobserved, and opening selection changes the distribution.

## Frozen empirical study

2,000 ORIGINAL 30-card, one-card-per-active-seat incumbent H220/H216/H196 games, independent, paired to their counterfactual one-round actions:
- FOUR: two 300-game cohorts 1753600000 and 1754600000.
- FIVE: two 300-game cohorts 1753700000 and 1754700000.
- SIX: two 400-game cohorts 1753800000 and 1754800000.

Verify all original deals, seat sizes, full publicly attributable source traces and independent replay. Only on a source history with r1 target>=3 compute every seat's own residual hand and make simultaneous local proposals. Compare full vs passive multicast: positive games and attributed senders, fixed-seat eligibility, positive messages among baseline losses, rank-useful forced substitutions, postponed current target, count advancement changes and seed witnesses. Keep other turns wholly frozen only for local comparisons. This experiment is **not** a full adapted strategy, has NO genuine challenger victory outcome, and may not result in promotion. Exact full-history changed-policy posterior and independent paired true-game holdouts must precede claiming any winner.

**Hypothesis H250-A:** Broadly distributed positive certificates can expand early SIX message opportunity far beyond fixed sender. **Competing H250-B:** universal broadcasting is counterproductive because it suppresses target advancement precisely when a seat actually possesses the target; passive mode may be more viable despite much lower capacity.

No three-player research. Preserve all raw cohorts, failure examples and limitations; do not change seeds after seeing outcomes.
