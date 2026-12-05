# Sequential best responses in SIX STANDARD

Status: **mathematical conditional expected-win guarantee; empirical challenger, not champion**.

Six players start with five cards each, disclose one card per simultaneous
round, and may not discuss or reveal hands once dealt. All actions are
determined by the player's own remaining hand, the public attributed history,
and the protocol agreed before dealing.

After three rounds, four expert seats are already coordinated publicly. Of
the two remaining seats, the **higher-index spare** follows
ConditionedSpareSix, computing an exact physical-card posterior conditioned
on the existing early shield. The **lower-index spare** then computes an
exact best response against the ENTIRE resulting fixed high-only policy.
Although the protocol was *designed* sequentially, the two people still
play simultaneously. There is no real-time signaling between them.

### Conditional noninferiority theorem

Fix a public history H and low spare seat p's observed remaining pair h.
Let P be the set of complete physical deals consistent with h, H, and
**all earlier decisions under the actual shield**. For each world W in P,
hold every other player's fourth-round deterministic response fixed to
the high-only protocol. Let q(a) be the physically weighted fraction of
worlds producing a win when p plays a, with the final compulsory round
scored exactly. Then the new low specialist selects argmax q, with the
old choice as the tie-break. Because the old choice is an option, the
expected win probability conditional on (H,h) cannot decrease.

Importantly the higher-index spare seat's optimized action is a known
FUNCTION of that hypothetical player's own pair and H; it is **not**
assumed to remain the old shield action. This avoids the invalid
simultaneous-independent-best-responses assumption.

This theorem guarantees **noninferiority in conditional expected value**,
not non-regression on each physical deal, not an improvement for the
hypothetical high seat (whose original reference assumed an unchanged
low), and not a globally optimal decentralized strategy. Individual
regressions are expected. Sequential conditional improvement does not
establish that the extra computation is worth its cost in physical play.

### Independent skepticism and reproducibility

The game's original engine and an independent physical trace replayer
must agree on all audited deals. Source policy receives only its own
cards, public history and seat; the posterior's *hypothetical* other
hands are not the actual hands and are never exposed to a player.
The original first three rounds must be unchanged. A separate test
compares high-seat responses with the frozen prior high-only policy.
The actual physical hand is permitted ONLY to outside auditors.

The first prospective feasibility experiment is two different 100-deal
cohorts (442600000 and 443600000), with a separate small developmental
sample at 444600000. The original high-only 10,000-deal confirmation
(440600000, 441600000) is **not** reused as an independent test of
this new sequential rule.

If feasibility runtime makes large samples impracticable, profile
exact posterior branching before claiming a practical improvement.
