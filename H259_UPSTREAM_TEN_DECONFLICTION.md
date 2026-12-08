# H259: Can a single short FOUR player shed a doomed 10 ONE ROUND earlier?

8 December 2026. [Code](h259_upstream_short_ten_swap.py) | [skeptical independent original 30-card replay](test_h259_upstream_short_ten_swap.py) | [frozen diagnostic](H259_FROZEN_UPSTREAM_SWAP_PROTOCOL.md).

**Motivation:** H257/H258 showed that at target10 in the FOUR penultimate round, with just two physical tens surviving, 33 of 115 observed triggers were losses **physically forced** by both short seats (2 and 3) each having an unplayable-alternative one-card 10. The champion won ALL other 82 physically salvageable target10 positions. Hence another penultimate lottery cannot rescue those 33 games.

**Wild alternative: reverse time by one round.** At the previous (third-last) round, both short seats were still active with TWO cards. In a doomed collision, both later hold 10. Retrospectively exchange one short seat's third-last card x with its penultimate compulsory 10: play 10 earlier, x later. Other players' cards remain frozen as in the actual H220 trace. This is a 100% legal physical one-card-per-seat original-deck action history, independently replayed under the actual rank-counting semantics. It may free the other short's 10 to count uniquely at penultimate.

**This is an omniscient diagnostic, NOT a live or coherent Bayesian policy.** The analyst identifies which of the two short seats to swap *after the game*. A prospective strategy would need to choose on private/public observations and recompute the changed-prefix posterior, with responses from the other players no longer frozen. Do NOT call any counterfactual successes actual victories.

**Predeclared data:** Reuse the two frozen H257 FOUR independent 1,200-game seed blocks, 1781400000 and 1782400000, solely for **mechanism diagnosis**. For each actual champion game, audit all attributable cards; find penultimate target10 with one prior public10 and exactly one remaining ten compulsorily held by each short seat. Verify incumbent loss. Replay independently both legal single-seat short-card swaps (seat2 or seat3, third-last into penultimate) with all other actions fixed, record if at least one swap rescues, if neither, and representative physical seed. Exactly 2 swaps per eligible forced-collision case. The result is a retrospective ceiling; no hidden hands are ever supplied to the actual champion.

**Why it matters:** If a significant fraction of these 33 compulsory endgame defeats can be rescued by a single seat's earlier move, this is a concrete research target for a strategically timed *short-seat deconfliction* protocol. If zero, even this one-step rewind cannot help, and early HIGH-regret FOUR rescue requires another mechanism. More important primary-group variants FIVE/SIX remain the majority of the current cycle's full game research via H257/H258.

No champion is promoted on an offline result.
