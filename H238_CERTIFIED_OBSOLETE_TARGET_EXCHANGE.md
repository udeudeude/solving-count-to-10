# H238 theorem and frozen protocol: safe last-target/obsolete temporal exchange

7 December 2026. Deduction from H236 precursor completion; written before any H237 or H238 cohort outcomes were inspected.

## Theorem (pointwise non-regression, ORIGINAL one-card STANDARD)

Let the game be at the **penultimate simultaneous decision**. Suppose seat `s` will also play in the final round, and `s` holds exactly two DISTINCT cards `(t, o)`, where `t` is the current target and `o < t` is already obsolete. Precisely **two** of the three physical copies of `t` have been publicly spent before this decision. This means `s` alone has the final copy of the currently required rank. Suppose the existing strategy would choose `o` now, retaining `t` for its final forced play.

**New action:** choose `t` now and retain `o` for the forced final turn.

**Claim:** For every physical original deal, for every simultaneous choice of the OTHER players in the penultimate round, and for every allowed last-round compulsory play, this change cannot turn a victorious complete game into defeat. This is a guarantee about REAL victories, unlike H233/H236's offline omniscient ceiling. It need not improve victories.

**Proof.** No other seat can play `t` in the penultimate round, since only `s` still has a copy. With the old choice `o < t`, nobody plays `t` in that round, so the old target stays `t`. If the old game ultimately wins, its compulsory final round must contain exactly one of each rank `t,t+1,...,10`, with `t` contributed by `s` and all the higher ranks uniquely supplied by other final-round players. Under the new choice `t`, the penultimate round advances at least to `t+1`, possibly counting additional uniquely played higher ranks in that round. The new compulsory final round still has every one of the old higher-rank contributions, unchanged; only `s`'s `t` has become the obsolete `o`. Therefore, regardless of how far counting already advanced, all still-needed ranks `t+1,...,10` appear exactly once in the new final round. The new game wins. QED.

The exact last-copy certificate and `o<t` condition are critical. **Sharp counterexample without obsolete:** FOUR at target `9`, penultimate hands `(9,10)`, `(1,10)`, `(2)`, `(3)`, with two prior copies of nine spent and one prior copy of ten spent. Old penultimate choices `10,1,2,3` stall; forced final `9,10` wins. Swapping to `9,1,2,3` counts nine immediately, but final `10,10` COLLIDES and fails. So an unrestricted last-target rule is not safe. The omitted 24 played cards can be supplied with the exact remaining original multiplicities, making this a valid physical cut state.

**Constructive rescue witness:** SIX at target `8`, residual ordered pairs `(8,7),(9,1),(10,2),(3,4),(5,6),(7,7)`, and all three-copy original-deck multiplicities satisfied by corresponding public prior plays. Old penultimate `7,9,10,3,5,7` stalls and cannot finish. New penultimate `8,9,10,3,5,7` counts straight to 11. Notice how the winning move plays an irreplaceable card EARLIER, not later.

## Empirical registration

H238 tests only this sound override **on top of frozen H220/H216/H196**, without altering any previous public decisions. With no change before the penultimate round, all Bayesian original-deal posteriors continue to be correctly conditioned. The final round is compulsory, so no altered-policy posterior is required. An optional player with two identical cards, or a FOUR short-handed player with one remaining card, makes no change.

Frozen independent original 30-card seed blocks:
- FOUR 1701400000 and 1702400000; 600 complete games per block.
- FIVE 1701500000 and 1702500000; 600 per block.
- SIX 1701600000 and 1702600000; 400 per block.

There are **3,200** true paired complete-game original physical deals in total, with two independent seed blocks per variant. Show source one-card rules, four-player 8/8/7/7, public attribution, independent replay, exact first-change fatal/obsolete certificate, paired actual victories and first changed/winning witness. The mathematical no-regression condition must be asserted in EVERY paired game and independently checked in synthetic exhaustive and random physical penultimate states.

Since non-regression is proved, a single authentic victory rescue is meaningful as a constructive witness of strict possibility; a win-rate enhancement still needs properly powered untouched independent holdouts for quantitative promotion, preferably two new 3000-deal blocks and paired exact p < .01. Zero THREE simulations.

**Wild hypothesis:** Information about card **timing** is more valuable than card conservation. Playing the essential last copy *now* can be safer than preserving it, even though a general protection intervention improved SIX's physical ceiling while decreasing actual wins in H229/H230.
