# H480 exact broadcast rank-10 finish theorem for FIVE/SIX STANDARD

December 11, 2026. This is a **conditional game-theoretic proof**, not an estimate of how frequently the condition can be reached. The proof emerged while correcting the H479 changed-prefix Bayesian smoke failure: the explicit legal minimum-card fallback is not merely a receiver1 channel. At target10, it makes **EVERY non-sender holding a non-10 card avoid 10**, yielding a distributed mutex without needing to know who holds a 10.

## Precise conditional claim

In original FIVE or SIX one-card STANDARD, suppose play reaches the penultimate selectable row (FIVE row5, SIX row4) with current target exactly 10 and the public two-row H479 sender0 certificate decoded as **bit1**. Assume sender0 followed the preagreed truthful H479 two-obsolete-rank policy, so it possesses at least one 10 before the response row, having played two distinct ranks strictly below the earlier public target. On this response row:
1. Sender0 plays 10.
2. Every other seat plays its **minimum** remaining card, which is 10 only if both its remaining cards are 10.

**The team is GUARANTEED to count through 10 either immediately on this response row or on the physically forced final row.** This holds for EVERY possible hidden allocation of the unplayed cards consistent with the original three-copy rank limit. No teammate reads another hand, and there is no afterdeal communication except publicly attributable cards.

## Proof

All FIVE/SIX seats have exactly two cards before the response. The sender holds at least one 10. There are only three copies of rank10 in the entire game, so at most two other 10s can remain. Every other seat with one 10 and one non-10 plays the non-10 as its minimum (all ranks are at most 10).

If no nonsender has two 10s, sender0 is the **unique player playing 10** in the response row. The current target10 advances to 11, an immediate victory.

If a nonsender has two 10s, that one seat is forced to play 10 in the response, making TWO simultaneous 10s (sender0 and that seat). Because the original deck has exactly three 10s, the sender held exactly one and there are no other 10s anywhere. After the response, the unique final surviving 10 is the other copy in the doubled nonsender's hand. FIVE/SIX then have a physically forced final row containing EXACTLY ONE 10. Current target is still10, so it advances to11 and the team wins. There is no third case.

The true signal bit1 also guarantees sender0's 10 is not lost during either earlier signal row: those rows consume initially obsolete ranks and the public initial target cannot exceed 10. The claim is conditional on actually reaching the penultimate response with target10. It does **not** assert that H479's early signaling increases the rate of reaching this state, or that either policy is globally optimal.

## Sharp FOUR failure

FOUR has short seats2/3 holding just ONE forced card before its seventh and final row. If sender0 has [10,1], seat1 [1,1], seat2 [10], seat3 [1], sender0 plays10 but seat2 cannot yield; exactly two 10s appear and the game ends in failure. There is NO eighth row to use a remaining 10. This counterexample is rank-count-consistent with the original three-copy deck.

## Test and strategic implication

[h480_broadcast_ten_certificate.py](h480_broadcast_ten_certificate.py) independently exhausts all rank10 ownership allocations of the full response hands for FIVE/SIX with sender0 holding at least one ten and at most three surviving tens, verifying the actual H479 policy response AND the forced row scorer for every allocation. [test_h480_broadcast_ten_certificate.py](test_h480_broadcast_ten_certificate.py) additionally tests the FOUR counterexample and proof edge cases. The exhaustive abstract hands use ones as harmless non10 fillers; this is a **rank10-only conditional theorem**, not an original 30-card empirical trial or a claim that every abstract allocation is reachable under H479.

Most important surprise: a SINGLE private ownership bit plus a public preagreed all-receiver minimum response is enough to guarantee finish from target10 in FIVE/SIX when the bit is certifiably delivered in time. The bottleneck is not terminal team action once the certificate arrives; it is *reaching target10 with a valid early certificate without losing more games by spending the message cards*. [H479](H479_FROZEN_EARLY_PRIVATE_TEN_BEACON.md) prospective original-deal trials must test that holistic opportunity cost. SIX's H477 retrospective fixed-prefix addressability was only 18/76 one-seat recoverable losses with any eligible other sender, so this theorem does not imply a large SIX championship improvement.
