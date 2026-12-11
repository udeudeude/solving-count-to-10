# H492 frozen original STANDARD rank-certificate cascade trial

2026-12-11. Prospective development protocol written **before any H492 original outcomes**.

## Motivation and primary variants

H490 independently source-verified H475's fixed-prefix repair gap by publicly visible target. In the existing previously used 600 original development games per variant, 4/5/6 all remain the primary focus: FOUR has 5 theoretical fixed-prefix rescues (all targets 8-10), FIVE 65 (52 at targets 4-7), SIX 114 (97 at targets 4-7). An after-game omniscient rescue is not a legal strategy.

This trial instead asks whether **publicly certified surviving numerical monopolies** at lower targets can be spent profitably in a single live response. A player can deduce the rank is unique in all residual hands when *exactly two* of its three physical copies already appear in public attributable cards. No other player's private hand is queried. The choice may nevertheless sacrifice a vital different card, so there is no pointwise win guarantee.

## Fixed playable policy arms

All arms follow the exact qualified original H384/H398/H196 champion on all earlier rounds. One legal final-choice intervention, at zero-based phase index FOUR 6, FIVE 4 or SIX 3 and only when public target is 4, 5, 6 or 7, is allowed. After FIVE/SIX's response row, the last remaining card is forced, without calling a Bayesian champion on an altered history. Interventions ONLY replace a champion selection **below current target**, never discard a proposed current-or-future rank.

* `cert_target`: When own hand contains the current target and public history records exactly two previously played copies, replace an obsolete proposed selection with that target.
* `cert_cascade`: As above, but choose the smallest publicly certified rank in own hand from current target through target+3 (capped at 10), using the lowest eligible rank.
* `rotate_claim`: A deliberately risky comparison that allows exactly one preagreed deterministic nominal seat `(target+phase)%players` to inject current target if held and one or two copies are publicly spent, when that seat would otherwise play an obsolete rank. This is an unorthodox early rotating claim, not a true ownership certificate.

These are complete predeal-agreed, own-hand/public-history policies; no teammate discussion, postdeal communication, simultaneous-action peeking or private-hand leaks. A certified rank cannot numerically collide on that row, but advancing the entire 4..10 chain is not assured.

## Physical design, comparison and stopping rule

Independent NEW development starts (two blocks of 300 each):

| Players | Block A | Block B |
|---|---:|---:|
| FOUR | 20409140000 | 20409141000 |
| FIVE | 20409150000 | 20409151000 |
| SIX | 20409160000 | 20409161000 |

Deal exactly thirty cards with three copies of 1..10, alternating 8/8/7/7 in FOUR and uniform 6/5 per seat in FIVE/SIX. Play one public attributed simultaneous card per active seat. FOUR stops after exactly seven full rounds with two unused cards, FIVE after six, SIX after five, or earlier upon winning. Each seed compares champion and all three challengers with independent champion policy instances and the same original dealer and seeded random generator; source independently replays every game, checks unchanged preceding rows and legal selections.

Report per arm separately per count and per block: actual victory bits, intervention counts, genuine paired rescues and regressions, exact two-sided paired probabilities, and concrete seed witnesses. Freeze necessary development advancement threshold as **both** blocks net-positive relative to incumbent plus pooled two-sided exact paired p<0.0025. If that gate fails, do not spend any championship holdout or promote a champion. If it passes, independently audit source results and only then prospectively freeze virgin untouched championship blocks.

Unlike H490, H492 is new playable original-deal research, but its source runs still constitute development, not independent confirmation. Three-player two-card variant is not optimized.

## Failure interpretation

If no action differs, the bottleneck is certificate scarcity. If the safe certificate changes actions but predominantly regresses, the sacrificed other rank's contribution dominates local singleton safety. If risky rotate sometimes rescues, classify collisions versus earlier/future chain damage; do not call a few successes a champion. Distinguish theorem (unique physical copy following two public plays), falsifiable hypothesis (benefit to team), and empirical game winners.

References: [H490 source complete](https://github.com/udeudeude/solving-count-to-10/actions/runs/48764557697), [H491 archived H490](H491_CAPTURED_H490_TARGET_RECORDS.json), [H475 oracle theorem](H475_EXACT_RESPONSE_HYPERCUBE_THEOREM.md), [qualified champions](standard_champions.py).
