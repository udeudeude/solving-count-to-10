# H183: optimal heterogeneous rank-one claim charters (2026-12-06)

## Exact theorem

The 30-card deck contains three rank-one cards. FOUR/FIVE/SIX STANDARD initial hand sizes are (8,8,7,7), (6,6,6,6,6), (5,5,5,5,5,5). Choose a preannounced subset S of seats. Every seat in S holding rank one claims it; all other holders avoid one (they necessarily have non-one collateral). There are C(30,3)=4,060 equally likely placements of the three rank-one positions.

Writing s_i for seat i's hand size and s_S for the sum of designated seat sizes, the **exact favorable count** is

    C(S) = sum_{i in S} ( binom(30-s_S+s_i,3) - binom(30-s_S,3) ).

Proof: each summand counts placements with at least one one in seat i and none in any other designated seat. These events are pairwise disjoint and exhaust exactly-one-designated-holder. Exhaustively comparing every subset yields:

| Players | Globally optimal fixed charter | Exactly-one / 4,060 | Probability |
| --- | --- | ---: | ---: |
| FOUR | Either eight-card seat alone | 2,520 | 62.069% |
| FIVE | Any two seats | 2,416 | 59.507% |
| SIX | Any two seats | 2,320 | 57.143% |

**Optimality against heterogeneous independent coins:** Suppose each seat holding one (or more) rank-one cards independently claims it with *fixed seat-specific probability* p_i. Conditional on the rank-one placements and on other coin probabilities, exactly-one-claim probability is affine in each p_i. Averaging placements preserves multiaffinity. A global maximum on [0,1]^players therefore exists at a vertex, where every p_i is 0 or 1. The enumerated deterministic charters globally maximize exactly-one-claim frequency over this **restricted** family. This is a stronger family than H179's *symmetric single-p coin* optimum (~45%). It does NOT bound arbitrary strategies depending on private other ranks, public history or repeated rounds, and does NOT imply more victories.

## Frozen H183 physical opening experiment

The fixed charter is seat {0} for FOUR and {0,1} for FIVE/SIX; these are exact maximizers. Four new legal opening variants: first-round-only charter; rotating charter each round target remains one; and each with a sound public last-copy certificate (when two rank ones are publicly discarded and own one remains, play it). Noncharter rank-one players choose duplicated non-one collateral if otherwise going to claim, or highest non-one if no duplicate. Outside charter rank-one intervention use the existing individual champion opening. After the usual 6/4/3-round cutoff a safe public-local minimum is used, **not the champion's mismatched Bayesian posterior**. An entirely separate omniscient last-two-round feasibility evaluator never selects live actions.

Frozen two independent **1,000-deal cohorts per FOUR/FIVE/SIX**, 6,000 original one-card physical deals; seeds 999400000/999410000 (FOUR), 999500000/999510000 (FIVE), and 999600000/999610000 (SIX). Verify independent combinatorial enumeration, four-player unequal hands, private-only live actions, exact rank-one singleton identity, source-game play/replay and public attributed histories. Record paired rescues and regressions. Feasibility is an exploratory upper bound, not actual victories. Four modes are multi-tested: only a credible consistent positive physical signal warrants a correctly conditioned full-game Bayesian challenger on untouched deals; no promotion before that separate test.

**Wild hypothesis ledger:** A tiny *temporary rank-one oligopoly* may defeat egalitarian independent volunteering despite everyone being identically motivated. Rotating this oligopoly after stalls might retain first-round precision while recovering hidden rank-one owners. Earlier H180's seat-zero-only policy performed worse on physical feasibility, so the cross-round claim is especially unproven and requires direct falsification.

No three-player research in H183.
