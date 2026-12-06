# H151 preregistered: single danger-round sponsor suppression (2026-12-06 UTC)

H149 mathematically favors small sponsor sets for an idealized target-occupancy event, but H148 and H150 establish that **using a two-sponsor rule for the entire opening physically destroys many otherwise recoverable positions**. Might a *short, targeted pulse* avoid that compounding cost? This is a new counterintuitive experiment: restrict the intervention to **exactly one preassigned public danger round**, then restore the unchanged opening for all other early decisions.

## Frozen interventions, target based on earlier data

The registered intervention is H148 pair_relay or triple_relay applied only at a selected zero-indexed public round. Round selection follows earlier H136/H137 first fatal public-rank observations and is fixed **before seeing H151 results**:

- FOUR: rounds 3, 4 or 5 (indexes 2,3,4); earlier fatal deaths clustered here.
- FIVE: rounds 2 or 3 (indexes 1,2).
- SIX: rounds 1 or 2 (indexes 0,1).

Each count therefore has either four or six fully declared experimental arms (two fanouts times number of designated rounds), plus the frozen champion opening. All players agree in advance to one specific arm; this is an exploration of protocols, NOT multiple conflicting live instructions or postdeal discussion. Each acting seat receives **only its own remaining hand, current target, already attributed public history, seat and fixed scheme**. Former champions H129/H141/H126 remain immutable. FOUR's 8/8/7/7 unequal hands are preserved and all cards are publicly attributed one per active seat and round.

## Exact offline evaluation, not a policy oracle

After the fixed physical deal and legal prefix, an **offline** evaluator sees all residual private hands and exhaustively answers whether ANY possible final two-round combination could have reached 11. This exact physical feasibility bit is a mathematical *upper bound*, not a legal strategy or a victory. Paired counters explicitly distinguish **newly feasible** openings and **newly impossible** openings on the same physical deals. A publicly exhausted future rank is an independent impossibility certificate. Source-game replays check each altered prefix. No actual opponent hidden cards ever enter `OneRoundTargetFanout.__call__`.

Six disjoint, newly allocated ORIGINAL physical cohorts, n=2,000 each, all separate from H148 and H150: FOUR 920400000/921400000, FIVE 920500000/921500000, SIX 920600000/921600000. [Reproducible implementation](h151_one_round_fanout.py), [skeptic tests](test_h151_one_round_fanout.py), [independent source jobs](.github/workflows/h151-one-round-fanout.yml).

## Hypotheses recorded before results

1. **Pulses beat saturation:** confining three-speaker detours to the most dangerous round might yield gains hidden by full-period H148's cumulative failures. UNTESTED.
2. **Round two is pivotal for SIX:** timing-localized intervention there might gain physical feasibility despite a globally harmful policy. UNTESTED.
3. **The effect is sign-changing:** the same collision rule might improve FIVE or SIX when late and degrade FOUR when early. UNTESTED.
4. **Safety beats occupancy:** even when a targeted pulse improves its isolated singleton chance, it may still destroy final physical feasibility through spending the wrong remaining rank. UNTESTED.
5. **No arbitrage from clairvoyance:** an offline physical ceiling cannot be treated as a deployable coordination strategy. MATHEMATICAL SCOPE REQUIREMENT.

A favorable developmental upper-bound delta only motivates a subsequent *legal complete-game strategy with correct changed-opening original-deal posterior* and later untouched independent victory holdouts. This H151 series alone cannot promote any champion. Baselines FOUR H129, FIVE H141, SIX H126; nine historical independent improvements.