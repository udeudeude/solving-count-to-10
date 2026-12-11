# H496 exact counted-certificate dominance theorem

December 11, 2026. This theorem resolves a previously ambiguous feature of H492's certificate experiments and supplies an exact post-play causal diagnostic. It **does not** create a predictive public signal or a directly improved playable strategy.

## Theorem (certified cascade: counted versus premature)

Consider the real FOUR/FIVE/SIX one-card STANDARD game at its **last selectable simultaneous row**: FOUR row 7, FIVE row 5, SIX row 4. Compare policy B to policy A on the same already-completed public prefix and identical hands. Every seat follows the same simultaneous rule except a subset of seats whose A action is an obsolete rank below the public target `t`; B instead plays a **different publicly certified unique** rank `v >= t` in its own hand, meaning exactly two copies of `v` have already appeared in earlier public history. These are precisely the admissible H492 `cert_target` and `cert_cascade` replacements. Every unaffected seat selects the same action in both rows, and in FIVE/SIX the next and final row is mechanically compulsory (one card per seat).

Let `c` be B's public target after the replacement row.

**If every replacement `v` satisfies `v < c`, B cannot turn an A victory into a loss.** (If there were no replacements, outcomes are identical.)

**If some replacement `v >= c`, B's game cannot ever win**, since this was the final physical copy of uncounted rank `v` (H494's extinction theorem). Consequently, for this precise experiment, every possible H492 certified-cascade regression must contain at least one premature last-copy burn, and a `cert_target` substitution is pointwise nonregressive.

This is an exact theorem conditional on a specified pair of simultaneous action policies, **not** a claim that an acting player can predict whether other players will complete the rank chain before selecting a card.

## Proof

Before the response row, A and B share target `t`, public history, and all hands. The replaced A cards have rank below `t`, hence cannot participate in any remaining singleton chain beginning at `t`. Each B replacement is guaranteed unique because two of the rank's three copies are already publicly discarded; distinct replacement ranks cannot collide with each other. Other current-row actions are identical. Therefore B's response row can only add unique relevant ranks, never eliminate a previously existing unique relevant rank, so its post-row target `c` is at least A's post-row target `b`.

For FOUR, that row is the final row. Thus if A has reached beyond 10, B necessarily has too.

For FIVE and SIX, suppose every injected `v < c`. Each affected seat's only remaining card in A is its injected future rank `v`; in B its remaining card is the obsolete rank that A played. All other seats have the same compulsory last cards in both worlds. As all changed cards have rank **strictly less than c**, the two forced final rows contain **exactly the same cards of every rank at least c**. If A wins in its last row from target `b <= c`, it must have a singleton copy of every rank from `c` through 10 in that row. B sees precisely the same singleton counts for those ranks and begins that row already at `c`, so B also wins. If B already won in the response row, the conclusion is immediate. This proves the first assertion. The second is exactly H494: after a certified `v` is played but not counted, all copies are exhausted and victory is permanently impossible.

## Evidence and scope

H493 [seven independent original physical and archive jobs passed](https://github.com/udeudeude/solving-count-to-10/actions/runs/48773814630), checking 1,800 H492 physical source games. Its audits classify H492 certified future injections as:

| Variant | Certified injections | Counted in response row | Premature |
|---|---:|---:|---:|
| FOUR | 13 | 2 | 11 |
| FIVE | 107 | 61 | 46 |
| SIX | 22 | 9 | 13 |
| **Total** | **142** | **72** | **70** |

The 70 premature injections are individual **irreversibly losing actions**, not 70 separate games, and not necessarily the direct cause of all **19 actual** H492 regressions. The theorem implies each of the 19 regressions must occur in a game containing at least one premature injection, but matching those at seed level is a separate falsifiable audit task. H492's `cert_target` had 15 changed selections and exactly no regressions, consistent with pointwise dominance. Its zero rescues are an empirical outcome, not a theorem.

Independent finite exhaustive response/final-row checks are provided by [test_h496_counted_certificate_dominance.py](test_h496_counted_certificate_dominance.py). They examine an abstract superset of physical single-card row configurations; the proof itself covers any number of seats and the correct FOUR/FIVE/SIX terminal geometry. The same theorem **does not** apply to interventions earlier in the game when players could subsequently make different strategic choices, or to uncertified ranks that could collide.

**Research implication:** Last-copy timing is the constraint, not merely a collision prediction. A rank owner's certificate can make the effect deterministically nonregressive only once the intervening counting chain is guaranteed. The unorthodox next experiment H495 tries the opposite action, conserving a certified future rank, but has no pointwise nonregression guarantee.
