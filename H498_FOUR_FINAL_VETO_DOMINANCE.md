# H498 FOUR final-row conservation is mathematically dominated

December 11, 2026. A critical design correction, recognized after the first four H495 original-development cohorts were inspected. It does **not** change the prospectively frozen H495 comparison, retroactively select a champion or consume holdouts.

## Exact theorem: a deferred unique rank cannot help FOUR in row seven

In the original four-player STANDARD game, the eighth round does not exist. Seats 0 and 1 have one extra unused card after the seventh full row; seats 2 and 3 play their last card. If the current public target is `t`, a long-handed seat would play a **certified unique** future rank `v>t`, and instead substitutes any obsolete rank `o<t` while all other simultaneous choices stay fixed, the team's row-seven target **cannot increase**. Thus this substitution can NEVER rescue a loss into a victory. It can only tie or destroy a victory.

**Proof:** Rank `o<t` cannot contribute to any singleton chain beginning at `t`. Since `v` has exactly two already-publicly-spent copies, no other current-row card can equal `v`, so the proposed original `v` would be a singleton. Replacing it by `o` removes one relevant singleton and adds no relevant singleton. The while-loop counting from `t` is therefore monotone nonincreasing under the substitution. There is no subsequent playable round in FOUR, so a card retained for an imagined later round has no value. The same proof holds for any number of simultaneous last-copy-certified future substitutions.

The result applies directly to H495's `last_copy` and `last_copy_far` interventions on FOUR. It **does not** establish dominance against H495's `scarce_copy` arm: if only one prior copy of `v` is publicly played, the proposed `v` could collide with another simultaneous `v`; withdrawing it might turn the other copy into a singleton. For FIVE/SIX this FOUR theorem does not apply because the preserved card is compelled to play in a genuinely existing final row.

## Concrete evidence and design lesson

In the first two independently submitted H495 FOUR cohorts, the qualified champion scored **248+235 = 483/600**, while `last_copy` scored **226+216 = 442/600**, with **0 rescues and 41 regressions**. The stronger `last_copy_far` restriction scored **245+230 = 475/600**, with 0 rescues/8 regressions. Both original FOUR cohort jobs and the separate H495 skeptical job passed; these are still original-source experimental results, pending separate second-source audit. The exact theorem explains why the **direction** of H495's FOUR preservation intervention had no chance of improving the winner count. The experiment remains preserved as an informative negative control, but future FOUR work must target earlier selectable rows, or an actionable count-chain rule, not late hoarding.

H495's broader FIVE/SIX hypothesis remains legitimately testable because a sixth/fifth compulsory row exists. [H496](H496_COUNTED_CERTIFICATE_DOMINANCE_THEOREM.md) provides the complementary theorem: injecting a publicly unique future rank is nonregressive when that rank actually counts immediately. Neither theorem makes the other players' simultaneous choices observable before acting.

Independent finite exhaustive row checks: [test_h498_four_terminal_veto_dominance.py](test_h498_four_terminal_veto_dominance.py).
