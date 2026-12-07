# H241: Correctly weighting H240's private-information obstruction

**7 December 2026.** PRIMARY variants: FOUR, FIVE and SIX STANDARD (exactly one simultaneously selected card per active player, 30 original cards, 3 copies of ranks 1..10). No computation on three-player two-distinct-card play. Original source: [H240 constructive two-world proof](H240_PRIVATE_INFORMATION_OBSTRUCTION.md).

## Question and result

H240 demonstrated a possible information set in which two equally weighted *adversarial* worlds demand opposing decisions. It did **not** establish that those worlds were equally likely under a uniformly shuffled original deck. H241 exhaustively sums the **correct initial-deal physical multiplicities** for every world consistent with H240's entire actor-0 private initial hand and the exact same public attributable prefix, assuming H240's fixed preagreed other-seat policy.

| STANDARD count | Compatible residual rank worlds | Weighted mass (arbitrary common scale) | Play 9 now succeeds | Play 10 now succeeds | Maximum own-hand/public-only success | Omniscient success | Value of revealing missing scheduling bit |
|---|---:|---:|---:|---:|---:|---:|---:|
| FOUR | 12 | 5,117,580 | 40.5128% | **59.4872%** | 59.4872% | 100% | 40.5128 points |
| FIVE | 2,520 | 16,568,204,616 | 25.8661% | **74.1339%** | 74.1339% | 100% | 25.8661 points |
| SIX | 63,000 | 769,216,245,822 | 21.4277% | **78.5723%** | 78.5723% | 100% | 21.4277 points |

**PROVEN within this precisely conditioned construction:** For each of 4/5/6, the entire compatible set splits cleanly into exclusively 9-winning worlds and exclusively 10-winning worlds. Both positive-mass groups occur. Conditional Bayes-optimal action is **10 now** in all three counts. H240's 50% equal-adversarial-two-world bound is mathematically correct but **is not the correct uniform-original-deal posterior**; using it as a population forecast would be wrong.

## Why exactly one bit is enough

The public prefix has already expended two 9s and one 10. Actor 0 holds the third 9 and a second 10. Exactly ONE other 10 survives, held by an unknown other seat. All possible last-two-round physical games therefore fall into two outcome classes under H240's preagreed private script:

1. If that other 10 is played **in the penultimate round** (seat 2's highest card, or FOUR's seat 3 forced singleton), actor 0 must play **9 now**: the two ranks are then uniquely counted consecutively.
2. If the other 10 is saved for the **final round**, actor 0 must play **10 now**, holding 9 for the final round to count 9 then the other player's single 10.

Every compatible world belongs to exactly one class, so one perfect binary message specifying the other 10's scheduling class is **necessary and sufficient for perfect choice at this information set**. The message is NOT available to actor 0 under H240's public prefix and no-postdeal-discussion rule. This is a mathematical sufficient statistic, **not a cost-free communication protocol**. A physically transmitted earlier public signal would change the prefix and requires its own correctly conditioned posterior and non-destructive play feasibility tests.

For FIVE/SIX, the relevant bit is simply whether the lone other 10 resides at seat 2 (max-first) rather than any other opponent (min-first). For FOUR it is whether the 10 resides at either single-card seat 2/3 rather than two-card seat 1.

## Physical original-deal weighting

For each complete proposed residual private assignment, restore each seat's full initial multiset by appending that seat's public earlier cards. The relative number of uniformly shuffled original labeled decks consistent with this rank assignment is proportional to:

`(3!)^10 / product_{seat,rank} factorial(initial_multiplicity[seat,rank])`

All seat-size factorials are constant and cancel in the conditional posterior. Using final residual ranks as freshly redealt cards, or counting each compatible rank world equally, would **silently use an incorrect prior**. The code checks nonnegative physical rank totals, exact original sizes FOUR 8/8/7/7, FIVE 6 each, SIX 5 each, public prefix compatibility and integral weights.

Exact integer masses for the two exclusive winning classes:

| Count | 9 winning mass | 10 winning mass |
|---|---:|---:|
| FOUR | 2,073,276 | 3,044,304 |
| FIVE | 4,285,540,224 | 12,282,664,392 |
| SIX | 164,825,048,340 | 604,391,197,482 |


## How rare is this exact obstruction in ordinary shuffled games?

The same exact integer masses determine the **unconditional probability of seeing this complete actor-private initial hand AND public prefix**, when H240's specified deterministic script is used. Multiply the mass by the constant product of original seat-size factorials, then divide by `30!` (all permutations of the 30 distinguishable physical cards):

| Count | Exact probability | Approximate chance |
|---|---|---:|
| FOUR | `27/33,888,869,300` | **1 in 1.255 billion** |
| FIVE | `25,568,217/2,115,546,554,921,800` | **1 in 82.74 million** |
| SIX | `58,620,351/6,769,748,975,749,760` | **1 in 115.48 million** |

The construction is a rigorous impossibility witness, but this particular exact scenario is extraordinarily rare even with its cooperative scripted setup. That is an important limitation on using H240 as an explanation for an appreciable share of ordinary champion losses. Nothing here estimates the prevalence of the *general class* of private-information obstructions, which may be much larger. A useful next diagnostic is to measure information-set ambiguity in **naturally encountered champion traces**, rather than extrapolate from this deliberately fabricated prefix.

## Cross-disciplinary consequence: a common-information coordinator

In decentralized control, Nayyar, Mahajan and Teneketzis's [common-information approach](https://arxiv.org/abs/1209.1695) represents a publicly informed coordinator that chooses **prescriptions mapping each actor's private information to an action**. The existing Count to 10 terminal codebooks have exactly this structural shape. H241 suggests using the same approach **one round earlier**: optimize an entire public prescription, including the information that its attributable card selections *will convey*, rather than treating card plays as if they were free text messages. A formally pure information-gain objective is insufficient because communicating through actual cards consumes the means of winning; the optimization objective must remain true game victory under the complete induced physical distribution.

A particularly testable hybrid objective would penalize public-card signaling by its measurable loss of **future-rank physical feasibility** while rewarding the **Bayesian action-value improvement**, not entropy reduction by itself. Its conditional likelihood must be recomputed under the entire new prescribed opening. This is a research hypothesis, **not an H241 tested strategy**.

## Verification, uncertainty and limits

- [Exhaustive enumerator](h241_posterior_obstruction.py) uses a fresh unique-rank counting implementation and enumerates 12 + 2,520 + 63,000 complete feasible residual assignments, with 30-card conservation checked on EVERY world. Zero contradictory worlds. The numerical outputs were executed in a local isolated Python environment.
- [Skeptical tests](test_h241_posterior_obstruction.py) separately exercise the actual `game.play` and `independent_replay` using both H240 possible actor choices over systematically selected full original games, verify all publicly attributed active seats and the exact public prefix, and assert the old H240 A/B witnesses appear with positive physical weight. [Passing source-engine verification](https://github.com/udeudeude/solving-count-to-10/actions/runs/47921907410).
- These are exact probabilities **conditional on one highly selected public history and one preagreed scripted policy**, NOT complete-game success rates, a comparison against H220/H216/H196, or evidence that 10 should generally be favored. No champion promotion, independent victory holdout or new optimality claim.
- Distinguish the proven **one-bit sufficiency** (for this restricted information set), the empirically evaluated exact integer prior, and the **untested hypothesis** that inexpensive earlier public play can convey this or related scheduling information in naturally encountered FIVE/SIX games.

**Next decisive falsifier:** Build a *non-sacrificial* public timing signal at FOUR round 5, FIVE round 3 and SIX round 2, conditioning hypothetical opponents' initial hands on the complete changed policy. Reject any signaling scheme whose physically winnable openings deteriorate; test actual paired complete games separately per count. Existing champions FOUR H220, FIVE H216, SIX H196 remain.
