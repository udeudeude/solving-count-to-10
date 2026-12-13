# H635: a success-conditioned information reversal that is entirely selection, not communication

**December 13, 2026.** [Exact original physical selection study](h635_success_filtered_future_channel.py) · [independent all-4,060-slot plus direct-information skeptical tests](test_h635_success_filtered_future_channel.py) · [dedicated two-job workflow](.github/workflows/h635-success-filtered-future.yml). H634 measured information in an opening rank-one claimant set across the *unconditioned original physical deck*. H635 instead selects only card deals under which the corresponding rank-one charter **successfully exposes a unique 1**, then computes the SAME pooled future-block ownership information.

**The surprising pattern:** In FIVE and SIX, adding a second public singleton-one nominee *reduces* information about ANY of the next one through eight future-rank blocks when conditioned on that charter's successful opening, but **increases** the information about all nine ranks pooled. FOUR moves in the opposite direction: its conditional information increases for every k. This is exact, **not causal evidence** that adding a nominee destroys anyone's information. Each charter is conditioning on a *different set of initial hands*.

## Exact physical experiment

On the original 30-card triple-rank deck, FOUR capacities are 8/8/7/7, FIVE six cards each, SIX five each. Exactly one card is played per active player; the game lasts at most seven/six/five simultaneous rounds respectively. A rank-one claimant privately holds at least two ones or holds one one and was publicly nominated before the deal. Compare {0} to {0,j}, j in {1 long,2 short} for FOUR, j=1 for FIVE, j=3 for SIX. Y is the public SET of players claiming one. Conditional on exactly ONE claimant, we measure, for each privately informed receiver i, the information in Y about the pooled counts held by opponents of any fixed k future ranks 2..10, conditional on i's own one count and own future-block count. The statistic averages over seats and uses integer original-card weights

`W(a,b) = product_i C(s_i,a_i) C(s_i-a_i,b_i)`.

The success-filtered physical mass is exactly `U * C(27,3k)`, where U is the 4,060-placement count of unique-one openings for that charter:

| Standard variant and nominee | One nominee U/4060 | Two nominees U/4060 |
|---|---:|---:|
| FOUR, add long seat 1 | 3108 | 2044 |
| FOUR, add short seat 2 | 3108 | 2121 |
| FIVE, add seat 1 | 2836 | 2476 |
| SIX, add seat 3 | 2560 | 2560 |

These first-rank marginal counts are **prior H345/H630 results**, independently reconstructed, not newly discovered winning rates.

## Exact *conditioned-population* information change in bits per player

| Next k ranks pooled | FOUR long | FOUR short | FIVE | SIX |
|---|---:|---:|---:|---:|
| 1 | +0.002275 | +0.002467 | -0.000776 | -0.002755 |
| 2 | +0.005038 | +0.005491 | -0.001780 | -0.006213 |
| 3 | +0.008464 | +0.009286 | -0.003145 | -0.010721 |
| 4 | +0.012811 | +0.014191 | -0.005125 | **-0.016804** |
| 5 | +0.018468 | +0.020781 | -0.008163 | -0.025170 |
| 6 | +0.026030 | +0.030099 | -0.012817 | -0.036548 |
| 7 | +0.036582 | +0.044236 | -0.018675 | -0.050349 |
| 8 | +0.051780 | +0.067162 | -0.015679 | **-0.050869** |
| 9 | +0.080914 | +0.126215 | **+0.102603** | **+0.097552** |

SIX's first-eight block loses 0.050869 conditional information bits while the complete nine-rank block gains 0.097552. **There is no paradox in Shannon information:** these are different conditional random variables and different sampling strata. As in H634, k=9 is an exact conservation identity, because knowing every future-rank total identifies the missing rank-one count.

## More important: a pointwise causal obstruction

H630 already proved that the added nominee's permission changes the public rank-one claimant set if and only if the added nominee privately holds EXACTLY ONE one. On precisely those deals, **the indicator that the opening has a unique rank-one claimant flips**. On all other deals the two charters produce identical claimant sets. Therefore:

**Theorem (same-deal successful intersection).** On EVERY physical deal for which BOTH charters achieve a unique rank-one claimant, the claimant identities Y are EXACTLY the same. Hence on that shared-success subset there can be no information change caused by a different claimant message. All observed H635 differences are entirely due to *conditioning on different successful-deal populations*, not any new message within jointly successful physical deals.

This holds for ALL three primary player counts, including FOUR's unequal seven-card seats. Independent weighted and literal original-slot counting verify the theorem. The exact paired both-success/old-only/new-only/neither original 4,060 rank-one layouts are: FOUR long (1652/1456/392/560), FOUR short (1729/1379/392/560), FIVE (1828/1008/648/576), SIX (1810/750/750/750). These are first-row, not complete-game results. **A statistical comparison that conditions on success can reverse its sign entirely through selection.**

## Skeptical verification and what this DOES NOT prove

Local Python execution passed all four independent tests: literal enumeration of every one of the 4,060 original rank-one slot triples for all primary counts, confirming the pointwise same-success identity; physically correct selected masses across all k=1..9; sign inversion assertions; and an independent SIX k=4 direct Kullback-Leibler information calculation that does NOT reuse the source's four-entropy implementation. **Both independent GitHub source jobs have PASSED**, including the full 4,060-slot skeptical checks, direct Kullback-Leibler validation and the literal nine-block exact curve: [verified run 49115032433](https://github.com/udeudeude/solving-count-to-10/actions/runs/49115032433).

No actual first-row filler cards, correctly policy-conditioned posterior over **seat-resolved surviving ranks**, or legal complete-game victories were evaluated. Global surviving *rank counts* are already public from the playing history; only private seat ownership is hidden. This conditional-stratum demonstration is a warning against selecting a policy because its historically **successful openings** appear more or less informative. H634's unconditional measurements and H633's single-future-rank measurements remain mathematically correct.

**Next falsifier:** Use *the same paired original physical deals*, observe complete attributed first rows, score predictions of *which private seats hold the remaining copies* for the next few needed ranks, and separately evaluate true legal complete-game victories with the correct altered-policy Bayesian likelihood. Preserve untouched championship holdouts and the December 2-8 historical pilot. Qualified champions remain FOUR H384, FIVE H398, SIX H196; THREE two-distinct-card remains reference-only.
