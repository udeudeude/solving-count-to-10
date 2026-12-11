# H464 exact FOUR last-round action threshold, and why a naive collision model misleads

**December 10, 2026. Exact theorem and fully enumerated artificial null model; not a champion gain.**

FOUR STANDARD's seventh round has **four active seats**, two cards are left unused afterwards, and only the first two seats may still have a private choice. Suppose one of these seats holds current target `t` and an obsolete card `o < t`. Let `K` be the **number of other seats that actually play t**, and let `C` be the event that every later rank `t+1,...,10` appears exactly once among those other seats' simultaneous cards. Holding their actual plays fixed, the result is:

- Play target `t`: **WIN if and only if `K=0` and `C`**.
- Yield to obsolete `o`: **WIN if and only if `K=1` and `C`**.

Therefore the exact conditional expected effect of *YIELD rather than playing target* given the acting seat's legitimate information `I` and a correctly conditioned model of teammates' **planned plays** is

```
P(K = 1 and C | I) - P(K = 0 and C | I).
```

This is a proof by target multiplicity and contiguous singleton counting, not a claim that either probability is available from true hidden hands to a live agent. If `t <= 7`, a yielded final row would require at least four distinct needed ranks among only three other seats, so **yielding can NEVER win FOUR from those targets**. For `t >= 8`, constructive winning yields exist, including H462's 8/9/10 rescue.

[Standalone executable exact source](h464_four_terminal_yield_threshold.py) exhaustively enumerates every ordered triple of the other players' rank choices that is physically **compatible with the acting player's target-plus-obsolete pair** and the original three-copy rank cap. This is an intentionally crude, *uniform independent action* thought experiment, NOT a true 30-card shuffled-deal posterior and NOT how champion players choose cards.

| Current target | Compatible ordered other-row choices | Target-now winning choices | Yield winning choices |
|---|---:|---:|---:|
| 7 | 998 | 6 | 0 |
| 8 | 998 | 42 | 6 |
| 9 | 998 | 192 | 48 |
| 10 | 998 | 728 | 243 |

For target 8 the naive uniform-choice model favors **playing target over yielding by 7:1** on this exact terminal success metric. However H461's real FOUR champion already coordinates choices using attributed public history and its Bayesian strategy. The actual H461 interventions were **1 ADD rescue / 19 ADD regressions** over 600 FOUR development deals and **0 YIELD rescues / 7 YIELD regressions**. Those are samples selected by private eligibility and a public nominee, NOT uniform random other rows, so the two ratios must not be interpreted as tests of the same distribution.

**Research consequence:** A useful challenger must model **which cards teammates PLAN to play, conditional on their known strategies and public history**, not merely how many copies remain in unknown hands. The statistic `K` is an unobservable future joint-action variable. It is not magically revealed by public rank counts. H410 previously studied exact anonymous full-support dominance; H464 is a compact final-round characterization and an explicit explanation of model misspecification, not a claim that a terminal Bayesian optimizer has been newly invented.

The same simple equality does *not* extend unchanged to FIVE/SIX's penultimate turn: yielding changes which private card is forced in the final round. H462's 3->2 exhaustion repair is precisely such a counterexample to naive current-row-only decision criteria.
