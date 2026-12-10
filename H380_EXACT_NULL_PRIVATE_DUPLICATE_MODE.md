# H380 exact null intervention: a private two-copy chart switch cannot change its action

**2026-12-10.** H378 registered a wild test named duplicate_future_favor: if a seat privately holds at least two copies of any rank larger than the current target, choose the favor_seen public rank nomination chart; otherwise use avoid_seen. H378 prospectively tested this as a potentially informative hidden-hand specialization. It is actually a pointwise no-op compared with avoid_seen in every legal STANDARD FOUR/FIVE/SIX game, for a reason independent of the empirical samples.

## Universal proof

At the terminal cut in the originally dealt physical 30-card game, private remaining hands are:
- FOUR after six complete rounds: (2,2,1,1). There is exactly one full round remaining.
- FIVE after four complete rounds: (2,2,2,2,2). There are two full rounds, but the last choices are forced.
- SIX after three complete rounds: (2,2,2,2,2,2). There are two full rounds, but the last choices are forced.

Later, hands only shrink. Hence *no active player has more than two cards when H378 terminal chart modes can act*. If duplicate_future_favor chooses favor_seen for a hand of length at most two, then that player holds two copies of the SAME future rank r, necessarily hand=(r,r). That player has exactly **one possible distinct card value** to play, r, so any chart outputs r. If the condition fails, it selects exactly avoid_seen. Thus every private action under duplicate_future_favor equals the corresponding avoid_seen private action for every possible own hand, public history and target; no hidden-hand leak occurs. The preterminal opening is identical, so induction over public rounds gives identical complete physical histories and results for every original deal.

**This is a proven universal null, not a merely observed match on 1,800 original deals.** H378 original verified sample does show equality in all three counts (FOUR 422, FIVE 200, SIX 75 wins, same mode-versus-cyclic divergence frequencies), but those empirical matches alone would not prove it. Source [source policy](h378_private_mode_mix_standard.py), [dedicated skeptical enumerations](test_h380_null_duplicate_future.py), [verified archived outcomes](H378_VERIFIED_ORIGINAL_RECORDS.json).

## Research consequence

The intriguing 'private duplicate changes public nomination behavior' proposal was doomed by the **terminal decision dimensionality**: at most two cards remain, and the only trigger for choosing a different rule also removes the possibility of a different action. This is an information-theoretic null channel, not an optimization failure. Genuine private signals in these late rounds must distinguish *different two-card hands* for which both choices are possible (for example {r,s} with r != s), or must be used earlier when three or more cards remain. Note that a private two-copy target certificate can still change decisions in earlier rounds when the holder retains three or more cards.

No extra game-world or holdout data is consumed by the proof. Champion H262/H216/H196 unchanged, no three-player work. The general lemma applies to any chart toggle conditioned only on possessing two copies of a future rank when total own hand size is at most two.
