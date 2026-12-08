# H250 exact distributed-pulse availability theorem (FOUR/FIVE/SIX STANDARD)

**Exact mathematics, not empirical win rates.** Studied: after the opening has uniquely counted rank 1 and rank 2, there are **exactly two physical copies of rank 1** unplayed. At the first postopening decision t>=3, suppose there are k=1,2,3 residual copies of rank t, and *solely for this policy-blind reference*, all two rank-1 and k rank-t tokens occupy uniformly sampled, disjoint remaining player slots. This is not the rank-conditioned champion posterior.

Let original active hand sizes be FOUR (8,8,7,7), FIVE (6,6,6,6,6), SIX (5,5,5,5,5,5). Residual seat sizes are respectively (7,7,6,6), (5,5,5,5,5) and (4,4,4,4,4,4). Write N for total residual slots and m_i for seat sizes.

**Distributed soundness theorem.** If every seat plays rank 1 only when it privately holds current rank t, and all seats otherwise suppress 1, then each visible publicly attributed rank-1 play certifies that specific seat held rank t, without revealing any hand and without talk after dealing. Because there are only two residual copies of 1, there are at most two distinct certified emitters. Each seat can suppress a false marker because its residual hand contains >=4 cards, strictly more than the two surviving 1s. This is a *one-round, zero-false-positive* channel, not guaranteed successful counting or a victory-safe strategy.

**Exact availability:** for each assignment of the two rank-1 positions a<b among N slots, let U(a,b) be the union of the associated whole seats and let u(a,b) be its number of slots. To have no seat with both rank 1 and t, all k rank-t tokens must lie outside these seats. Therefore

P(any qualified sender) = 1 - [ sum_(a<b) C(N-u(a,b),k) ] / [ C(N,2) C(N-2,k) ].

This sums over **all** unordered physical rank-1 placements. The exact fixed-seat-0 probability, checked independently by inclusion-exclusion, is

P(seat 0 qualified) = 1 - C(N-m_0,2)/C(N,2) - C(N-m_0,k)/C(N,k) + [C(N-m_0,2) C(N-m_0-2,k)]/[C(N,2) C(N-2,k)].

These formulas were independently implemented by a positional slot enumerator (direct enumeration of C(N,2)*C(N-2,k) placements, with k=1,2,3 for each count) and by the condensed seat-union enumeration. Agreement holds for all nine conditions.

| Players | Residual target copies k | Exact physical worlds | Any-seat qualified worlds | Any-seat probability | Fixed seat 0 probability | Availability multiplier |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| FOUR | 1 | 7,800 | 3,126 | 40.08% | 11.58% | 3.46x |
| FOUR | 2 | 89,700 | 57,204 | 63.77% | 20.70% | 3.08x |
| FOUR | 3 | 657,800 | 510,970 | 77.68% | 27.79% | 2.80x |
| FIVE | 1 | 6,900 | 2,150 | 31.16% | 6.23% | 5.00x |
| FIVE | 2 | 75,900 | 40,150 | 52.90% | 11.63% | 4.55x |
| FIVE | 3 | 531,300 | 360,550 | 67.86% | 16.28% | 4.17x |
| SIX | 1 | 6,072 | 1,512 | 24.90% | 4.15% | 6.00x |
| SIX | 2 | 63,756 | 28,116 | 44.10% | 7.91% | 5.57x |
| SIX | 3 | 425,040 | 249,600 | 58.72% | 11.31% | 5.19x |

**Critical limitations:** k is not known to acting players; some t copies may have been spent in the opening and rank-dependent public decisions condition their distribution. These are idealized first-decision opportunities, NOT forecasts for winning play or even for natural postopening opportunity rates. The exact certified action is potentially expensive: a true target holder is forced to play obsolete 1 instead of the needed current rank, delaying completion, and a false-message suppression may spend a valuable >=t rank. A competing *passive* version alters no eligible player's incumbent choice, but emits only when a true target holder was already going to play 1. [Frozen H250 2,000-original-deal census](H250_FROZEN_MULTICAST_PROTOCOL.md) explicitly measures these rival effects without claiming adapted victories.

The new cross-disciplinary conjecture is that **distributed, lossy, attributed OR-certificates** might beat appointing a single perfectly authenticating sender as an information resource, but can lose overall as a counting protocol. This is not a proven actual-game improvement. Confirmed champions remain FOUR H220, FIVE H216, SIX H196.
