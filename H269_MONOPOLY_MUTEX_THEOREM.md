# H269: Exact public-mutex + private-monopoly certificate for FOUR, FIVE, SIX

Date 2026-12-08. A narrow and potentially valuable theorem connecting H262's successful public rank monopoly with the private multiplicity certificates explored previously.

## Theorem

At the third-last round of FOUR, FIVE or SIX STANDARD, suppose **exactly one** of the three copies of the current target rank has previously been publicly spent, leaving exactly two. The active remaining-hand sizes are FOUR (3,3,2,2), FIVE (3,3,3,3,3) and SIX (3,3,3,3,3,3), respectively. Let `o` be any publicly elected owner; other seats do not know each other's cards. Modify an exclusive-target mutex:

1. The elected seat, if it holds target `t`, plays `t`.
2. Regardless of owner status, any player holding **both** surviving copies of `t` may play exactly one `t` on a privately certified monopoly.
3. Every other nonowner intending `t` chooses a non-`t` card if it has one; all other plays remain as intended.

Then **exactly one target card is played if and only if either the owner holds target OR some player privately holds both remaining target copies**. Otherwise zero target cards play. In particular, a private monopoly override **never produces a collision of the target rank**, and it rescues every owner-vacant / double-target-single-holder state that the unaugmented FIVE/SIX mutex would suppress.

**Proof:** If the appointed owner holds one or both targets, it plays `t`; any other holder has at most one target and at least one non-target (all hands have at least two cards), so defers. If the owner lacks `t` but a nonowner privately has both copies, that player can prove from its hand and publicly spent count that no other target copy exists elsewhere; it plays `t` uniquely. If neither condition holds, the two surviving copies belong to two distinct nonowner players; each has a non-target alternative and defers. The cases are exhaustive.

**FOUR edge resolved:** The unaugmented mutex may fail its owner-vacant => zero target property when a short nonowner is forced to play `[t,t]`. The private certificate correctly treats that compulsory double-target play as a unique, safe claim. This is why the augmented result holds across all THREE distinct standard hand geometries.

## Independent mathematical verification

The stand-alone [h269_monopoly_mutex_checker.py](h269_monopoly_mutex_checker.py) imports no simulator or policy code. Exhaustively enumerates every elected owner, every placement of the two surviving target cards (same seat or distinct seats), and every possible baseline one-card choice; non-target ranks can be normalized because only target/non-target matters for the target-uniqueness theorem.

Executed locally on 2026-12-08:

| Players | Exhaustive local states | Newly unique target counts versus simple mutex | Target collisions |
|---|---:|---:|---:|
| FOUR | 1,440 | **216** | 0 |
| FIVE | 18,225 | **4,860** | 0 |
| SIX | 91,854 | **21,870** | 0 |
| Total | **111,519** | **26,946** | **0** |

These counts are **UNWEIGHTED mathematical configurations**, not actual original-deck game frequencies, posterior probabilities, or new complete-game wins. Crucially, an earlier target success can disrupt successor-rank chains or consume valuable options. No claim of overall weak dominance, positive net victories, or a mathematically solved game is justified.

## Subsequent empirical falsification

This suggests a new (H269) contender: add the exact private monopoly override to a verified public rank-owner charter at the third-last round (especially H268 SIX), and rebuild the complete Bayesian likelihood under the altered opening. Do not retrofit H268's frozen policy or evaluation seeds. Independently preregister new FIVE/SIX and, if warranted, FOUR tests, compare full-game actual wins on paired original deals and untouched holdouts. A zero-collision theorem alone is insufficient for champion promotion.
