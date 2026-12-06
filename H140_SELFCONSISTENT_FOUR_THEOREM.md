# H140: exact self-consistent Bayesian team planning for altered FOUR openings

**Prospective design, 2026-12-06 UTC.** FOUR is the most tractable proving ground because after its first six simultaneous rounds it retains six cards, hand sizes 2/2/1/1, with only seats zero and one choosing between two rank values. H138's rank-deferral policy changes earlier plays, so passing that altered transcript to H129's original-opening posterior would be a mathematical error. H140 constructs a correct new posterior *for the actual new policy*.

## Theorem (exact conditioned prior and coordinate monotonicity)

Let `P` be the publicly fixed deterministic H139 FOUR opening with mode untouched, last or scarce. A terminal public prefix `h` consists of six attributed simultaneous one-card rounds. For each seat, enumerate its possible residual hand of the known size (2,2,1,1), reconstruct that seat's entire initial rank multiset by adding its own six attributed past cards, and replay `P` from the first round. Retain only hands for which every earlier choice agrees with the actual public transcript. Retain only complete residual allocations using each publicly unspent physical card exactly once.

Because all physical initial deals are uniformly shuffled and the pre-deal protocol is deterministic, each compatible full rank-world of initial hands has multiplicity

`6**10 / product(factorial(initial_rank_count[seat][rank]) for seat,rank)`.

Here `6**10=(3!)**10` accounts for the labeled copies of ten ranks. Multiplicity is a positive integer, and its sum is the exact initial physical-deal mass conditional on public `h`. No original H110/H129 choice-likelihood is used. The actual private hand of a seat is always in a compatible world because the actual opening used `P`. At the terminal step, all players compute the same contingent table from **public** `h`, independently selecting their own action from their own residual hand. Neither hypothetical opponents' hands nor the true opponents' hidden cards are inputs to a live action.

Initialize seat-zero and seat-one private-pair action tables with the legal, history-agnostic H139 anonymous terminal policy. Optimize their exact conditional expected team winning mass by coordinate changes that are accepted only when strictly beneficial. Every accepted change strictly increases the exact mass; therefore the resulting plan's true conditional expected victory probability is **at least** H139's for every visited eligible public history. It need **not** preserve individual H139 victories, and it proves **nothing** about outperforming H129's different opening.

## Independent skeptical verification and experimental design

[Source](h140_selfconsistent_four.py) · [tests](test_h140_selfconsistent_four.py) · [frozen two-cohort development](.github/workflows/h140-selfconsistent-four.yml).

Two fresh 260-deal physical original-engine samples: seeds 896400000 and 897400000, no H137/H138/H139 seeds used. Compare three legal revised-opening modes, untouched/last/scarce, each with anonymous terminal versus corrected physical-deal team terminal, plus H129 champion on the **same** original 8/8/7/7 deals. All changed traces are independently replayed; tests verify actual residual hands belong to the reconstructed rank-world support and terminal actions equal their own pair's public contingent table. Report rescues and regressions, with per-count proper confidence if a contender warrants untouched independent replication.

This is an answer to one major methodological obstacle: full Bayesian inference **can** be recomputed for a new opening rather than silently reusing an invalid old likelihood. Computational tractability for five/six players remains a separate problem, especially because their residual-world counts can be much larger.

## Unorthodox hypothesis, prior to experimental results

**H140a:** A collision-reducing early protocol can look bad when combined with naive, history-independent late reasoning; its correct *policy-conditioned* posterior may recover enough hidden information to unlock otherwise unreachable wins. **Testable** by paired H139 versus H140 on identical changed openings. Failure would suggest that excessive early target delays, not merely weak terminal inference, dominate the rank-deferral cost.

**No champion promoted by a theorem about a different opening.** FOUR H129, FIVE H127 and SIX H126 remain independently confirmed champions pending full-game tests and independent holdouts.
