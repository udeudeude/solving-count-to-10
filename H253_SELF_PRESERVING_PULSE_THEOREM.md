# H253: self-preserving resource-neutral pulse, a strict information improvement on H251

**2026-12-07 new mathematical theorem and reproducible private-state program**, no actual victory claim. This is a third experiment in the cross-disciplinary idea of maximizing **useful information per indispensable card**, rather than channel bit accuracy at any physical cost.

## Preagreed private/public-only code

At the first postopening round, if the public target t>=3:

1. Compute original incumbent one-card choice a from own hand and publicly attributable earlier plays.
2. If actor holds BOTH 1 and t and a is already obsolete (<t), choose 1. This sends a truthful positive certificate **without deferring any useful current/future rank**.
3. Otherwise apply H251's deliberately noisy suppression: if a=1 and actor lacks t, replace 1 with another obsolete q in 2,...,t-1 if held; otherwise keep a even if that leaves an ambiguous 1.

A publicly attributable 1 continues to mean only the disjunction **"that seat holds t OR has no available obsolete alternative q in 2,...,t-1."** Decoding this as an unconditional true target holder is forbidden.

## Two pointwise theorems

**(A) No new useful rank expenditure or count delay.** Every changed action swaps one rank below current target for another rank below that target, and all current/future count targets are monotonic. Therefore the immediate public count advance is identical for any simultaneous other-player choices, and a legal subsequent physical card-play schedule can be coupled by swapping obsolete identities. This is a *physical feasibility* statement, not identical later policy action behavior or guaranteed victories.

**(B) Strictly more authentic positives than H251, without adding false positives in the same original private decision.** H251 already retains rank1 when an eligible true target-holder's original incumbent card is1. H253 additionally sends rank1 whenever the holder has rank1 and t but its original action is a DIFFERENT obsolete card. This can only convert a H251 non-rank1 event to a TRUE rank1 event; target-absent hands have exactly the same H253/H251 action. Consequently on the same source set of privately eligible decisions, the count of true rank1 positive messages weakly increases, false rank1 messages remain exactly equal, and target advance remains identical. It is not an information Blackwell-dominance theorem for all full public-history observation distributions, which change as policies adapt.

**Sharp example:** at t=3, sender hand (1,2,3,7), incumbent choice 2 (obsolete): H251 sends 2 and conveys no affirmative rank1 pulse; H253 spends obsolete 1 instead, authenticating rank3 possession while preserving numerical counting and future useful cards. Nonholder (1,1,4,5) at t=3 with incumbent1 must still send ambiguous rank1, rather than expend useful4/5.

## Independent exhaustive arithmetic

An independently coded bounded private-state enumerator (separate from the committed H253 and H251 source implementation) examined **522,352** unweighted private-hand/target/incumbent-action triples for hand sizes4..7, ranks1..10, rank1/2 maximum2 copies and other ranks maximum3, target3..10. Results:

| All bounded cases | H251 true rank1 | H253 true rank1 | NEW true rank1 | Unchanged false rank1 | Costly useful replacements |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 522,352 | 19,992 | **51,860** | **31,868** | 4,194 | **0** |

Thus H253 creates **2.594 times as many true positive private messages** within this particular *unweighted synthetic candidate state set*, at exactly the same false-positive count. This is NOT a physical initial-deal posterior, not natural incumbent gameplay frequency, and not victory prediction. An independent original-deck skeptical test suite is registered with [source](h253_self_preserving_pulse.py) and [tests](test_h253_self_preserving_pulse.py).

## Strategic interpretation

The correct next comparison is not more wordier signals, but two independently seeded fully physical STANDARD 4/5/6 cohorts that measure natural H253 additional true rank1 messages in champion defeats and the posterior value of the explicit ambiguous two-clause signal. A subsequent full-game trial must recompute the correct original-30-card posterior conditioned on H253 altered public histories, with no opponent hand leakage and independent holdouts. H252 currently tests the weaker H251 version first; do not silently replace its frozen code while trials run.

**Confirmed champions unchanged:** FOUR H220, FIVE H216, SIX H196. No THREE computation.
