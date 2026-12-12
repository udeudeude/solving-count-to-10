# H546 frozen: risk-safe SIX opening with fully conditioned complete-game continuation

Frozen 2026-12-11, **before examining any H546 full-game outcomes**.

## Research question
H543/H545 established that SIX's public rank-4 risk chart (mask 7 on fixed first-three masks `(1,1,2,2,4,4)`) reduced first-row irreversible rank exhaustion from 68/600 to 14/600. That did **not** establish a higher chance of winning. H521 showed a different protected opening lost 8 games per 600 despite nearly eliminating early deaths. H546 tests the actual H543 protocol in complete ORIGINAL physical-deck SIX games, without borrowing the unmodified H196 Bayesian likelihood.

## Precommitted protocol
- Exactly thirty cards, three of each rank 1–10; SIX players, five cards each, one publicly attributable card per active player per simultaneous round, five rounds maximum. No speech, card revelation or hidden-hand transfer after the deal.
- First round, each seat applies `h543_four_rank_mask_trial.role_pick(own_hand, seat, 6, 7)`, without peeking at opponents.
- Rounds two and three: unchanged `pre_h191_standard(6)` policy on own hand, public target, public attributable history.
- Fourth round: reconstruct a common public posterior of residual original physical five-card hands, conditioned on **every choice of this H546 first-three-round policy**. Use existing exact public team planner with initial physical combinatorial weights, 10,000-world cap, two passes, and H196's forward/reverse portfolio ordering. Each acting seat indexes the common predeal codebook only with its own residual two cards. If the public posterior exceeds cap, fall back to pre-H126 legal policy. Reject any supported-plan case where the actual private pair has zero support, rather than silently borrowing the champion prior.
- Fifth round: compulsory last card per seat; preserve true simultaneous rank-once semantics. Reproduce physical round count and publicly identified cards.

## Comparison and decision gate
Matched original-deal seeds: cohorts **20412160000** and **20412161000**, 300 games each, not used in H543/H521 or champion confirmation. Compare (a) qualified H196 champion, (b) new rank-safe first-three rounds followed by weak pre-H126 fourth-round policy, (c) identical rank-safe opening followed by correctly conditioned exact planner. Same future policy in (b)/(c) isolates the fourth-round planner's contribution; matched H196 comparison estimates overall benefit. Record literal per-seed winner bits, matched rescues/regressions, first-row count-through3/4 and public fatal rank exhaustion, exact posterior coverage, and independently replay all archived original outcomes. Report exact discordant-pair two-sided p, cohort directions and failure examples. Restrict conclusions to development games.

Promote only after strictly more wins than H196 in **both** cohorts, exact two-sided paired p **below 0.0025**, no newly introduced hidden-hand information, and a subsequent separate independent physical audit and virgin holdout; otherwise retain SIX H196. No FOUR/FIVE champion changes, no THREE optimization, no virgin holdout consumption in H546.

## Counterintuitive preregistered competing hypotheses
A. H543's first-round survival margin translates into complete-game rescues once likelihood is properly conditioned.
B. Strongly preserved lower-rank cards instead induce unfavorable later seating/temporal congestion, so the protected opener lowers full-game success despite reducing provably fatal openings. The latter would corroborate H521 and refute treating early card survival as a sufficient objective.

This is not a proof of optimality or a blanket claim that the chosen posterior approximations are globally optimal.
