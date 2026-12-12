# H594: exact two-actor tempo-coordination matrix in original FOUR/FIVE/SIX

December 12, 2026. This builds on the original physical all-count
[H593 withholding paradox](H593_WITHHOLDING_PARADOX_ALL_STANDARD.md)
without claiming H590's prior exact joint-repair theorem as new.

## New theorem: a 2-by-2 coordination game in all three STANDARD variants

For **each** original 30-card FOUR/FIVE/SIX configuration documented in H593,
retain **the same physical deal, identical earlier publicly attributed rows,
same own private hands, and identical other seats' penultimate actions**.
Let seat 0 choose **8 or 10** and seat 3 choose **3 or 9**.
All four combinations are physically available simultaneously to those seats.

| Seat 0 / Seat 3 | Seat 3 chooses 3 | Seat 3 chooses 9 |
| --- | --- | --- |
| **Seat 0 chooses 8** | **WIN possible** in final row; now 8 -> 8 | **Impossible** even with full open hands; now 8 -> 8, last 9 spent |
| **Seat 0 chooses 10** | **Impossible** even with full open hands; now 8 -> 9, last 10 spent | **WIN immediately** in penultimate row; 8 -> 11 |

This is a literal coordinated binary *equality game*: encode seat 0's 8
and seat 3's 3 as one matched pair, and seat 0's 10 and seat 3's 9 as
another matched pair. Either matched pair can lead to victory; both
mismatches are terminally impossible, regardless of later cooperation.
Thus **the same seat-0 card can be winning or losing depending entirely on
an unknown simultaneous action by another seat**. Conversely, the same
seat-3 choice's value depends on seat 0.

The positive \`(8,3)\` cell can win in **two different final rows in FOUR**,
and one in FIVE/SIX. The \`(10,9)\` cell counts 8,9,10 in the penultimate
row and wins immediately. In both mismatched cells, a still-required rank
becomes publicly extinct: 9 for \`(8,9)\` and 10 for \`(10,3)\`.

## Complete reproducibility

The *identical legal original deals and prefixes* are printed in
[H593's theorem](H593_WITHHOLDING_PARADOX_ALL_STANDARD.md).
[New independent skeptical test](test_h594_two_actor_tempo_matrix.py)
physically enumerates every possible remaining full row in all twelve
original-physical games (4 scenarios per count), independently implements
the rank counter, checks rank-by-rank deck conservation and unchanged
public prefix, and additionally runs the canonical \`game.play\` +
\`independent_replay\` on each successful and unsuccessful physical trajectory.

This is a strict **open-hand coordination and information-coupling
example**, not an information-theoretic impossibility theorem for all legal
protocols: players can preagree on a matching deterministic action codebook,
but may not know whether the other actor possesses the necessary card.
The constructed witness does **not** show that either player's
unconditioned private policy should automatically play 8,10,3 or 9,
nor does it prove a champion improvement. Such an action model must be
inferred entirely from publicly attributable prior plays, the acting
player's own hand, and a policy-reconditioned original-deal posterior.
There is no actual secret discussion, hand reveal or hidden-hand access
inside live policy code. Correct FOUR 7, FIVE 6, SIX 5 simultaneous
row limits apply and FOUR long hands leave unused original cards when
the final row is reached.

## Exact team-game payoff and independent-action penalty

Encode seat0's 8 as binary 0 and 10 as binary 1, and seat3's 3 as
binary 0 and 9 as binary 1. On these fixed original physical worlds,
team victory is possible **if and only if the binary choices agree**.
If the two seats independently choose their respective 0 options with
probabilities `p` and `q`, then the conditional probability of a
mathematically winnable suffix is exactly

`p*q + (1-p)*(1-q)`.

At `p=q=1/2`, this is only one-half, despite *both* perfectly matched
pairs being successful. A preagreed deterministic coordinated pair
achieves certainty **on these particular physical deals** without
postdeal talk. Correlated public randomness could also match perfectly,
but is not necessary for this example: the difficulty in general is
unknown private *availability* and policy inference, not an obligatory
one-bit communication channel. A worst-case opponent choosing either
binary option independently can prevent every **fixed** seat0 choice
from guaranteeing success within the restricted 8/10 two-action subgame.
This does not establish an impossibility result for a team playing its
own preagreed common protocol, and FOUR has an additional obsolete card
outside this particular restricted subgame.

## Why this matters

A policy that greedily optimizes rank-8 progress or last-copy conservation
seat-by-seat can choose an **incompatible off-diagonal pair** of individually
plausible actions. Because favorable outcomes occupy exactly the two
diagonal cells, the target is a **distributed action-codebook** rather than
a scalar local veto. Explore preannounced common signals selecting a
matched tempo, using only public and private-legal information; evaluate
complete-game wins on fresh paired seeds separately in FOUR/FIVE/SIX.
This extends the H593 deliberate stall lesson with a concrete simultaneous
coordination problem. H590 had already demonstrated a different
two-actor fixed-row repair barrier, while H372/H588 had already tested
various solo last-copy interventions. Do not conflate these results.

**Status:** Formal witness is independently locally checked. Dedicated
GitHub original-engine CI run must complete before claiming remote
verification. Champions remain FOUR H384/FIVE H398/SIX H196; all virgin
championship holdouts untouched. THREE secondary, seven-day pilot
historically scored.
