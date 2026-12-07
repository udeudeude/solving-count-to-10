# H205 independent information-theoretic consequence: collateral reveals most missing-owner bits

**2026-12-06. Mathematical inequality plus H203 held-out measurements, not new complete-game wins.** Source: [H203 untouched two-block results](H203_COMPLETED_RESULTS.md), [H203 test and seeded source](h203_passive_collateral_standard.py). This note was derived after H203 results, independently of the pending H205 complete-game experiment.

## What is being measured

After a **zero rank-one claim in H186's first round**, the known charter has the following exact consequence: the three copies of one are each held by exactly one of FOUR outside-charter players. Exactly one outside-charter seat is missing one. In FIVE, all outside seats have six initial cards; in SIX, all outside seats have five initial cards. Physical-deal permutation symmetry therefore makes the missing seat M uniform among those FOUR seats *conditional on the zero-claim event*. Its entropy is exactly **H(M) = log2(4) = 2 bits**.

Let Y be the complete publicly attributable FIRST-round non-one plays, and let f(Y) be the frozen H203 trained public classifier's estimate of the missing seat (equivalently the seat it avoids when selecting a rank-one holder). Because this is a predealt deterministic function of Y, it does not consult anyone's hidden hand at play time.

If the conditional classification error probability is e, Fano's inequality gives:

    H(M | Y) <= H(M | f(Y)) <= h2(e) + e log2(3),

so:

    I(M ; Y) >= 2 - h2(e) - e log2(3).

This lower bound requires no assumption that H203's classifier is optimal. It does require genuine **missing-seat** predictions; H203 selects a presumed HOLDER, not a missing seat! Thus **H203's holder success rate by itself is NOT an estimate of missing-seat decoding error e**, and the formula MUST NOT be applied to 9136/9827 or 15004/17002 as if they were missing-seat identification success rates.

This distinction is important: a chosen rank-one holder is correct whenever it is any of THREE valid holders. A trivial fixed seat already succeeds 75%; it may convey ZERO information about the 2-bit missing-seat identity. Claiming >=1.5 bits from a 93% holder hit rate is mathematically INVALID.

## The weaker, VALID information implication from holder success

The holder classifier DOES yield a weaker nonzero information certificate. Let A=f(Y) be the selected purported **holder**, and let r=P(M=A) be the probability that A is actually the unique missing seat. Given A, the event M=A has probability r; otherwise M lies among the other three. Entropy maximization and concavity imply

    H(M|Y) <= H(M|A) <= h2(r) + (1-r) log2(3),

hence

    I(M;Y) >= 2 - h2(r) - (1-r) log2(3).

Using H203's separately held-out chosen-holder errors as r, FIVE r=1998/17002 yields an empirical lower bound **0.0791 bits**; SIX r=691/9827 yields **0.1594 bits**. This is NOT 1.5 bits. A conservative illustrative two-count Bonferroni 95%-family Wilson upper bound for r gives estimated minimums about **0.0728 bits FIVE** and **0.1485 bits SIX**. The inequality is exact conditional on true r and the uniform missing seat, while numerical lower estimates and coverage are statistical under a random physical-deal model. A direct four-class missing-seat decoder can certify a much stronger result, if its accuracy warrants it. That is H206's separate, preregistered question.

## An actionable new measurement

To quantify public information rigorously, construct a decoder that estimates the **unique missing seat** among the four outside candidates using only the public first-round transcript. A natural deterministic decoder uses the same H203 per-seat score table but predicts the *minimum* rather than the maximum likelihood-ratio seat, breaking ties publicly. Evaluate its exact missing-seat accuracy on untouched deals, with separate estimates for FIVE and SIX.

Only after a true missing-seat error rate is measured can we give a Fano lower bound, with confidence intervals under random-deal sampling. Then compare information bits with *actual* victories: a high-bit public signal may still destroy critical future ranks.

## Why this note matters

This is an explicit **false-start corrected before publication**: raw 93% vs 75% rank-one HOLDER success does not imply recovering 1.5 of 2 bits about the unique absent owner. Fano applies to a four-way decoder, not a three-of-four set-membership decision. The unusual and potentially fruitful next test is whether the joint visible collateral ranks effectively identify the **one person who cannot help**, a negative-knowledge problem.

No H205 complete-game outcome is implied. Current champions FOUR H189, FIVE H188, SIX H196.
