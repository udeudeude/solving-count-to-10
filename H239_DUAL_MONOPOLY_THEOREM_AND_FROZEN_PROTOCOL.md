# H239: dual-last-copy temporal inversion (theorem + frozen true-win trial)

7 December 2026. Registered before any H239 complete-game results, with no changes to the original H237/H238 registered modes, seeds or claims.

## Theorem: a second pointwise-safe last-two-turn swap

In FOUR/FIVE/SIX one-card STANDARD, at the penultimate simultaneous round let an actor with **exactly two distinct remaining cards** hold the current target `t` and another card `u>t`. Suppose **two physical copies of both t and u have already been publicly played** (the ORIGINAL deck has exactly three copies of each). The actor therefore monopolizes the last copy of **both** ranks. Suppose the current champion chooses `u`, retaining `t` for the final forced round.

**Claim:** Replace that choice by `t`, leaving `u` for the final forced round. This intervention cannot turn a winning original game into a loss, regardless of opponents' unseen hands and simultaneous actions. It can create a victory.

**Proof:** In the reference round, `t` cannot be played by anyone else, because the actor holds its only surviving physical copy and chooses `u`. Thus the count remains at `t`. The `u>t` played now cannot count. Since it was the **last** physical copy of `u`, the reference final round cannot contain `u`. Since every victory must count every rank from `t` through ten, the reference **cannot win**. Replacing `u` with `t` therefore cannot spoil a victory. After the swap, `t` can count immediately, and `u` may count in the forced final turn; success is sometimes possible. This is a sound *dominated-action certificate*, not a promise of higher average win rate. QED.

**Contrast:** H238's earlier theorem safely replaces an **obsolete** `u<t` (even when the reference can win), given the final-target-copy condition. H239 combines both certificates: intervene when the penultimate actor holds sole remaining `t` and the chosen alternative is (A) obsolete, or (B) a higher rank whose sole remaining copy the actor also owns. At most one actor can certify sole ownership of `t`, so the two safeguards cannot accidentally interfere. Both retain original-champion opening history and its correct original-deal posterior.

**Sharpness:** The existing FOUR physical cut `t=9; (9,10),(1,10),(2),(3)` with initial penultimate choices `10,1,2,3` WINS by playing `9,10` on the final round. Without requiring two `10` cards publicly spent, swapping to `9,1,2,3` loses because the final round plays two tens. Therefore, the new high-card guard must not be relaxed indiscriminately.

**Constructive high-card rescue cut:** FOUR target 9, residual `(9,10),(2,3),(2),(4)`: reference plays `10,2,2,4`, stalls at 9, last `9,3` also stalls, LOSS. The swap plays `9,2,2,4`, counts 9, then final `10,3` counts ten, WIN. All residual multiplicities are compatible with the original deck. As with random cut audits, this is a **physical cut-level witness** and no claim is made about a full reachable champion prefix. True complete-game witnesses are the point of the frozen trial.

## Executable and independent numerical checks

`h239_certified_dual_monopoly.py` calls the current count-specific H220/H216/H196 champion first and overrides only this **penultimate** play. It compares physical paired original-deck actual wins under three policies: frozen champion, H238-only, H239 combined. For each genuine completed game, independently replay candidate and champion traces, assert original 4/5/6 active-seat shapes (FOUR 8/8/7/7), and assert the pointwise order **H239 >= H238 >= champion**.

`h239_independent_dual_cut_audit.py` is a deliberately separate counterfactual cut evaluator (no champion policy code, no internal original simulator). In 12,000 genuine 30-card shuffled physical partitions PER count, it takes the final one/two cards for each seat, tests every qualifying high-card dual-last-copy pair and enumerates **all** other-seat penultimate choices; the target is deliberately set to the actor's lower card. Results, independently executed before committing: 

| Standard seats | Qualified *cut states* | Complete other-seat joint choices | Strictly rescuing *choice cases* | Regressions |
|---|---:|---:|---:|---:|
| FOUR | 11,469 | 21,990 | 868 | 0 |
| FIVE | 13,302 | 178,441 | 13,158 | 0 |
| SIX | 10,109 | 258,518 | 22,365 | 0 |
| **Total** | **34,880** | **458,949** | **36,391** | **0** |

**Critical limitation:** These are **cut-level counterfactual cases with a deliberately selected current target**, NOT 458,949 full-game plays; many selected targets may not be reachable through any preceding legal public play sequence. A strictly rescuing choice is not an actual independent game win, and these cases are highly correlated. The theorem is general; the enumeration is only a separate implementation audit and mechanism illustration. Compare complete-game results separately. No THREE computation.

## Frozen next actual-win experiment and decision rule

Independent paired original 30-card physical seeds, all previously unused for H239:
- FOUR starts `1711400000`, `1712400000`, 350 complete games each.
- FIVE starts `1711500000`, `1712500000`, 350 complete games each.
- SIX starts `1711600000`, `1712600000`, 250 complete games each.

**1,900 genuine paired deals**, three policies each, separated by count and by independent seed family. Prospective primary endpoints: count-specific actual-win rescues (H239 relative to champion), *incremental* rescues over H238, number of certified high-card interventions, zero regressions, exact matched discordance probability, and independently replayed earliest physical witness. Do NOT pool counts for winner selection. Candidate can be called an actual-win-rate champion only after new untouched **2 x 3,000** deal holdouts for that count, both positive and one-sided/paired significance appropriately corrected across counts. For development report, two-sided exact paired p < 0.01/3 and both blocks positive, with explicit caveat that positive outcomes are rare under a logically one-sided-safe certificate.

## Infrastructure and handoff

At observation on December 7, 2026, the H238 Action run 47900483680 and recent unrelated pushes had `startup_failure` **with zero job records**, while older Actions were successful. This is a runner/startup issue, **not an experiment finding**, and cannot justify repeating identical failing workflows or inventing H237/H238 results. H239 source and frozen seed families are committed for execution after successful runner restoration. New code does not change old champions or posterior weights. Preserve the unorthodox hypothesis as **time ordering of two essential ranks held by one private player**, not merely preserving physical resource inventories.
