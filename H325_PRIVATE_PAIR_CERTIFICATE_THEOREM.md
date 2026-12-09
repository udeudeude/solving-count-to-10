# H325: Private two-copy certificates defeat the single-custodian coverage dilemma

**Exact structural theorem, independently verified December 9, 2026, FOUR/FIVE/SIX STANDARD.** This follows H324's uniform-residual target-pair null but the important **collision-safety statement holds pointwise for every physical allocation**, without any distributional assumption. [Reproducible source and independent enumerator](h325_pair_certificate_geometry.py).

Suppose exactly ONE copy of a **still-needed current target rank** has already been publicly spent. Exactly TWO physical copies remain. A publicly preselected seat is nominated the sole ordinary claimant. Introduce this additional privately executable rule: **any nonowner holding BOTH surviving copies is allowed to claim that rank**. The nonowner can recognize possession of two from their own hand alone. This does not require another player's cards, any after-deal discussion, or public hand revelation.

## Pointwise theorem

Under the idealized claimant rule in which other nonowners with only one copy abstain, there can NEVER be two designated claimants for the target:

1. If the nominated owner holds at least one copy, no nonowner can hold both (only two exist).
2. If some nonowner holds both, the owner holds zero, and no other nonowner can hold both.
3. Therefore there is at most one claimant under the charter, for **every original physical allocation**, even with nonuniform or adversarial hidden hands.

Moreover the certificate weakly improves the probability and pointwise indicator of **uniquely playing the current target this round** relative to an otherwise identical sole-owner rule: it changes only arrangements where a nonowner has both target copies and the original owner has none. In those states it creates exactly one target claimant. This does **not** imply better full-game victories, preserve other rank resources, or guarantee that abstention from the target is physically possible for all singleton holders.

## Exact null-model gain across the PRIMARY variants

Uniformly place the two residual copies in the existing hand slots, N slots overall and s_i slots at seat i. If seat o is nominated, the sole-owner unique-claim count is D - C(N-s_o,2). The new certified count adds **sum over nonowners i of C(s_i,2)**, divided by D=C(N,2). These counts are exact for the clearly specified uniform-slot null. Independent direct enumeration of all physical slot pairs checks every possible owner, all primary player counts and both post-first and post-second-round hand-size layouts.

| After one round | Sole owner uniquely claims | Owner + private pair certificates | Extra unique claims | New designated collisions |
| --- | ---: | ---: | ---: | ---: |
| FOUR (7,7,6,6), owner 0 | 154/325 (47.38%) | **205/325 (63.08%)** | 51/325 | 0 |
| FIVE (5 each), owner 0 | 110/300 (36.67%) | **150/300 (50.00%)** | 40/300 | 0 |
| SIX (4 each), owner 0 | 86/276 (31.16%) | **116/276 (42.03%)** | 30/276 | 0 |

After two rounds the corresponding improvements are FOUR 111 to 146 out of 231, FIVE 70 to 94 out of 190, and SIX 48 to 63 out of 153. The pointwise no-additional-designated-collision result does NOT depend on the uniform-slot null, whereas these numerical percentages do.

## Why this is not already the solution

A one-card rule must still play a physical card if a singleton nonowner has nothing other than the target, even if nominated to abstain. That can collide with the owner or the certified duplicate holder. The theorem only guarantees no **extra voluntary designated claimant collision** under the idealized charter, not zero full-game rank extinction. The action of a certified duplicate holder might forgo a valuable other-rank play and change later public information. The actual original-deck conditional posterior after first-round rank-dependent plays is NOT uniform, so these percentages must not be used as live posterior beliefs.

**Research implication:** The SIX H323 certificate and mutex protocols should be compared with a newly precommitted H325 middle-round rule that combines a public sole custodian with this precise **two-copy private monopoly override** for any still-needed target whose first copy has already been spent. Reconstruct the entire altered original-deal Bayesian likelihood and use independent paired complete games. Do not retrofit this override into H323's frozen cohorts. The substantive hypothesis is that private certificates can recover coverage without the severe collision hazard of multiple ordinary claimants; improvement of complete-game victories remains untested.
