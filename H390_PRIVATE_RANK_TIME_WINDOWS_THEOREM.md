# H390: exact private rank-to-round time-window and forced-appointment theorem

Frozen independent mathematical investigation, 2026-12-10. Applicable to **FOUR, FIVE and SIX STANDARD one-card/active-seat Hunter's Count to 10**, not the secondary three-player distinct-two-card rule. This is a **proof of necessary private information constraints**, not a claim of new whole-game victories or a strategy using opponents' hidden cards.

Let `P` be the number of active seats (4, 5 or 6), `m` the number of compulsory simultaneous rounds remaining, `t` the public current required rank, and `v>=t` a still-required rank. The full original 30-card game has exactly three copies of each rank and counts through ranks in ascending order, one newly revealed card per active seat per round. If winning play eventually **counts** rank `v` in round `r` among the `m` remaining rounds, its round obeys the closed interval:

```
earliest(v) = ceil((v - t + 1) / P)
latest(v)   = m + 1 - ceil((11 - v) / P)
earliest(v) <= r <= latest(v)
```

**Proof:** By the end of round `r`, every rank from `t` through `v` must have counted, requiring at least `v-t+1` distinct played cards, but only `P*r` actions have occurred. Therefore `r>=earliest`. After round `r` begins, ranks `v` through `10` (inclusive) must all count in round `r` or later, requiring `11-v` actions, but only `P*(m-r+1)` actions remain in those rounds; therefore `r<=latest`. Both inequalities are necessary even with omniscient team coordination. A round may count fewer than P ranks, never more. If `11-t>P*m` the public prefix is already mathematically unwinnable.

A seat can privately, without communicating or inspecting any other hand, certify that it holds **all copies still unplayed** of a needed rank `v` whenever `own_count(v)=3-public_play_count(v)>0`. Call its distinct certified necessary ranks `K=(v1<...<vk)`. Winning requires the seat to choose distinct **strictly increasing** round appointments `r1<...<rk`, with `earliest(vi)<=ri<=latest(vi)`. This injective interval assignment is an exact *local necessary condition*. If no such assignment exists, defeat is already certain with full information, even when every rank remains physically present. If **every** feasible assignment puts `v1` in the current round (`r1=1`), playing `v1` now is *mandatory* for any victory. This produces a new forced-card certificate when `k<m`, beyond H382/H384's saturation `k=m`.

**Concrete examples, verified by enumerating all possible private assignments:**

1. FOUR, `t=5,P=4,m=2,K=(5,)`: rank5 has appointment interval [1,1]. The sole last surviving rank5 is forced NOW despite the owner monopolizing only one needed rank, `k<m`.
2. FOUR, `t=5,P=4,m=3,K=(5,6)`: ranks5 and6 must both count by round2. The only increasing assignment is (1,2), so rank5 is forced immediately **with one slack round**.
3. FIVE, `t=1,P=5,m=3,K=(1,2,3)`: all three ranks have `latest=2`; three distinct obligatory seat actions cannot occupy two rounds. This **proves physical impossibility**, even though H382's elementary `k=m` certificate alone would nominate rank1. The latter can prescribe a necessary card in an already unwinnable game.
4. SIX, `t=6,P=6,m=3,K=(6,9,10)`: feasible appointment (1,2,3), so rank6 is forced immediately; it is not a promise the other seats can complete the count.

The implementation [`h390_private_time_windows.py`](h390_private_time_windows.py) enumerates these tiny private injective assignments, labels `impossible`, `forced`, or `optional`, and returns no information about actual opponents. [Independent skeptical tests](test_h390_private_time_windows.py) enumerate all abstract chronological count sequences for all 4/5/6, every target1..10, up to seven rounds, checking that the formula NEVER rejects a feasible counting sequence; a separate Cartesian assignment enumerator checks the private forced/impossible classifications. The GitHub workflow [H390 source verification](.github/workflows/h390-private-time-windows.yml) is separate.

**Falsifiable application:** On the same *unmodified* early FOUR/FIVE/SIX champion prefixes, count how often this stronger window theorem forces an *earlier* legal action before the H382 failed cut; classify whether the prefix is already unwinnable and whether the action differs from the champion. A new playable changed-opening policy needs a completely reconstructed original-30-card posterior before being compared on new paired full-game deals; do NOT transplant H262/H216/H196 likelihood to it. Never interpret these necessary conditions as sufficient full-game winning certificates.
