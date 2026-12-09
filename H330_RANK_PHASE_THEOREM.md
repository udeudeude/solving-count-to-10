# H330: Exact reachable second-round phase and monopoly charter

**Theorem (pointwise, all 4/5/6 STANDARD variants).** Each rank has exactly three original physical copies. Immediately after round one, if the game has not already won, its still-needed current target rank has been publicly played exactly **0, 2, or 3** times, never exactly 1. Proof: a rank occurring exactly once in the just-completed simultaneous row belongs to that row's unique-play set. The counter starts at one and advances through consecutive members of that set. The first rank where advancement stops therefore cannot have occurred exactly once in that same row.

*Phase 2 exposed:* precisely one target copy remains. Every player holding it may autonomously claim it, and exactly one target will appear. No nominee election or opponent-hand information is necessary. This guarantees immediate unique target play, not eventual victory.

*Phase 0 exposed:* all three remain. Appoint a public nominee who claims if holding any copy; additionally authorize any other player holding **all three** to claim, via a private numerical monopoly certificate. All other players holding target abstain if they have another card. At most one authorized claimant exists for every physical deal. In round two the FOUR/FIVE/SIX hand sizes are respectively (7,7,6,6), (5,5,5,5,5), (4,4,4,4,4,4), so all players possess more than the three total copies of one rank and have a legal nontarget fallback. Thus **zero target collisions in phase 0**. Phase 3 is already irreversibly lost for that rank and cannot be rescued.

**Exact null, distinct from true policy-conditioned posterior:** Under a uniform choice of three residual target slots among N slots, with owner capacity s and other capacities s_i, unique authorized claims occur in C(N,3)-C(N-s,3)+sum_nonowner C(s_i,3) of C(N,3) placements. Both the formula and independent exhaustive slot-triple enumeration agree:

| Players | Round-two target spent 0, fixed seat-0 nominee | Probability |
|---|---|---:|
| FOUR | 1706 / 2600 | 65.6154% |
| FIVE | 1200 / 2300 | 52.1739% |
| SIX | 904 / 2024 | 44.6640% |

These probabilities are **not** conditional on a real observed first-round transcript, which is strongly policy dependent; they predict no game victory rate. The pointwise zero-collision property does not require uniformity, but the displayed probabilities do.

**H331 prospective experiment:** First round H317 duplicate/cyclic; in round TWO apply the phase 2 guaranteed claim or phase 0 charter, preserving the H323 certificate rule's already-nontarget intended moves; round THREE retain H323. Calculate final decisions using a newly replayed original-30-card posterior. This actually changes an eligible second round, unlike H326's unreachable one-spent rule. Compare two untouched development blocks, never championship holdouts. Opposing hypothesis: preventing a target collision or forcing a unique count may discard high-value future cards or erase informative public signals and reduce final wins.
