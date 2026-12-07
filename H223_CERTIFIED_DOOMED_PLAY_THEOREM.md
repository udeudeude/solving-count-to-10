# H223: provable last-copy veto and a pointwise nonregression theorem

7 December 2026. Independent arithmetic/combinatorial audit completed **locally** before the repository test workflow. No empirical champion promotion is claimed.

## Theorem (private, local, one-card STANDARD)

At the beginning of a simultaneous one-card round, the public count needs rank `t`, and there are `a` active players. Player `s` is about to play rank `y>t`. Exactly **two copies of y have already been publicly spent**, so this card is the sole surviving copy. Either of the following two public/private certificates suffices to establish that choosing y makes eventual victory impossible:

1. **Capacity gap:** `y-t+1 > a`. The team cannot uniquely play all of t through y in the same round because it has fewer than `y-t+1` simultaneous plays.
2. **Private predecessor monopoly:** There is some `k` with `t <= k < y` for which the player holds every surviving physical copy, i.e. `hand.count(k) == 3 - publicly_spent(k) > 0`. Playing y precludes playing k simultaneously, and no other seat can play k in the current round.

In either case, the current round cannot advance past y. The final surviving y has nevertheless been spent, so the team cannot ever count y afterward. This is **proof**, not a sampled probability; it uses the original triple-copy physical deck, one simultaneous card per active player, public attributable history and one private hand. It exposes no other player's hidden hand.

A **terminal-only wrapper** that precomputes the existing champion's actual planned move, changes it to another privately held rank *only if one of these certificates holds*, and otherwise leaves it untouched has a stronger property: **it cannot turn ANY baseline victory into a loss**. If the two traces ever first diverge, at that first divergent round the original baseline selected a certified-doomed move on the same public prefix and same private hand. Consequently that baseline game could never have won. On every baseline-winning physical deal the wrapper never deviates, so it produces the identical successful trace. This is pointwise, not a confidence interval. We restrict overrides to the first of the two final rounds so the existing opening and its original-physical Bayesian reconstruction remain unchanged; the wrapper does not transplant an incompatible posterior.

*Sharpness:* When `y-t+1=a` and other players can uniquely supply ranks `t..y-1`, playing y **can** advance past y. Merely being a future sole copy does NOT justify a veto. Likewise, holding only some surviving predecessor copies is not a valid private monopoly certificate.

## Independent finite check, performed 7 December 2026

The standalone `h223_exact_veto_audit.py` reconstructs the original `game.play` unique-rank advancement rule independently, and exhausts **all multisets** of the other `a-1` simultaneous ranks from 1..10 that do not contain y for every `a in {4,5,6}`, `1<=t<y<=10`. It checks 23,760 applicable capacity-gap cases and 204,930 applicable private-predecessor-absent cases; there were **zero counterexamples**. Eighteen sharp boundary witnesses exhibit progress past y when `y-t+1=a`. Because advancement depends only on rank multiplicities, not assignments of those ranks to other seats, all multisets suffice. All physically valid hands are included in this larger enumeration.

## Why this matters / next actual-game test

Our H219 obsolete-only guard can sometimes worsen physical outcomes because it protects even a near future rank that *might* be counted immediately. H223 separates **provably doomed** uses of scarce cards from merely risky ones. Apply the certified terminal veto to frozen FOUR H220, FIVE H216 and SIX H196 separately; run original physical paired games. Check for any rescues, and independently audit that regressions are **exactly zero**. If a regression occurs, it is a broken implementation, theorem assumption or game replay, not sampling noise. Lack of rescues would still be a useful negative result: it would show the optimized champions already avoid this simple class of dead moves.

**Wild hypothesis ledger:** A future-rank conservation rule conditioned on *provable* death can be universally safe, unlike the heuristic conservation rules H219/H220; terminal only is a low-risk testing ground. Its strict benefit to current optimized champions remains an untested **hypothesis**. Proved pointwise nonregression is not proof of a positive improvement.

Current verified champions remain FOUR H220, FIVE H216, SIX H196. All research targets FOUR/FIVE/SIX, no THREE computations.
