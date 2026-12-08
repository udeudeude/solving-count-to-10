# H251: a zero-useful-expenditure *noisy* channel (wild hypothesis)

**Mathematical theorem / tested code, NOT an actual-win champion.**

H250 shows universal *perfect* authentication via public obsolete rank 1 may suppress a false rank-1 play by spending a rank still needed later. This suggests deliberately surrendering zero-error decoding to preserve physical resources.

## Preagreed one-card action rule

At first postopening index 1 when public target t>=3, a player computes its own incumbent choice a from its private hand and the publicly attributable history. If a is not 1, do not change it. If a is 1 and player holds t, do not change it. If a is 1 and player does *not* hold t, replace 1 with the smallest other obsolete rank in 2,...,t-1 if held; **otherwise keep 1**, even though this is a false positive for a stronger "I hold t" interpretation.

The receiving team interprets any attributed public 1 as a **true disjunction**:

> This seat holds current target t, OR this seat holds *no* other obsolete rank in 2,...,t-1.

Neither clause is individually certified. Public silence proves neither. Incomplete information can itself be useful: the second clause says the seat's residual cards are concentrated in numbers >=t (apart from rank 1), which may indicate future bottlenecks.

## Exact physical neutralization theorem

Every changed action substitutes one obsolete rank (1) with another obsolete rank (<t). Therefore no changed action ever expends an additional presently or subsequently necessary rank, and the simultaneous count advance is exactly unchanged regardless of other seats' choices. For any original complete physically legal future play sequence, replace its first future expenditure of that substituted obsolete rank by the retained rank 1, if there is one; then all subsequent count targets and win status are identical. This is an existence/coupling theorem for physical sequences, **not** an assurance that the actual adapted public-conditioned policy will follow that sequence. It does not automatically improve winning probability.

A formal zero-error "I hold t" protocol cannot retain this universal no-useful-expenditure property: for hand (1,1,4,5), target 3 and an incumbent plan to play 1, suppressing the false marker requires playing 4 or 5, which is not obsolete. H251 simply leaves that 1 visible and accepts the ambiguous message.

## Independent skeptical enumeration

A standalone enumerator, independently of H249/H250 action implementations, exhausted residual private multisets of sizes 4,5,6,7, rank1 and rank2 multiplicities <=2, others <=3, and targets 3 through 10 with baseline 1 and target absent. Exactly **29,184** bounded ineligible states: 24,990 possess spare obsolete substitutes; 4,194 lack them and therefore emit an ambiguous rank 1. All 29,184 actions are physically valid, use only obsolete ranks, and satisfy the disjunction. These synthetic cases are **unweighted** and not original-deal probabilities. The exact figures independently match H249's 4,194 forced-useful private cost cases.

Source: [h251_zero_cost_noisy.py](h251_zero_cost_noisy.py). Full skeptical private and original one-card engine tests: [test_h251_zero_cost_noisy.py](test_h251_zero_cost_noisy.py).

## Experiment recommendation

H250 already measures the full-authentication passive alternative. In any original qualifying H250 source round, H251 has exactly the same TRUE incumbent positive rank-1 plays and exactly as many extra *ambiguous* rank-1 observations as H250's passive *forced-useful* substitutions. Thus H250's frozen original-deal counts enable a predeclared **zero-new-cohort** estimate of H251 signal precision and volume without risking seed reuse for strategy tuning. These are observational messages, not wins. A new adapted receiver would need a correct changed-opening original-deal posterior, genuine 4/5/6 paired complete games, and independent holdouts.

This belongs in the unorthodox ledger as a noisy-channel coding challenge: can reducing information fidelity to avoid damaging cards actually win more than zero-error signaling?