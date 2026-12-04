# Correctly conditioned public four-responder control after a changed opening

## Problem and theorem

For six-player STANDARD Hunter's Count to 10, let a deterministic, precommitted one-card opening policy B generate three rounds of publicly attributable history H. Each player then has two private cards. The remaining deck is exactly the 12-card residual multiset inferred from H. Each of the six players must play one card simultaneously in round four; round five, if needed, is compulsory.

The public conditional distribution consists of **full assignments** of residual private pairs that reproduce H when B is replayed for every seat. Weight a full allocation by the number of distinguishable physical card-copy assignments it represents. The same H and B give every player the same conditional distribution. No actual opponent private cards enter a player's decision.

Let T_B(H) be the best expected payoff obtained by selecting the highest-scoring *three-seat common-public contingency map* from the precommitted four modes (fixed, productive, reverse, collided). The public selector's max includes the fixed mode; therefore T_B(H) is conditionally no worse than the fixed three-seat plan **under that same opening B**.

Freeze the selected trio's public pair-to-action maps. For each of the remaining three candidate seats p, form the exact physical-world-weighted payoff for each possible private pair t and each of its two card actions a:

    S_B(H,p,t,a) = sum_{compatible worlds w with pair(p,w)=t}
                       weight(w) * I[all legal moves complete the count]

Fix every other player's public-contingent action, and let A_B(H) be the best expected payoff after publicly choosing whichever eligible fourth seat maximizes its total improvement over its baseline pair-to-action map. For every reachable live H,

    A_B(H) >= T_B(H).

This follows by separate maximization for each private pair and then public maximization over the three eligible seats, including the option to retain baseline actions. Each change is accepted only when its exact weighted expected payoff strictly improves. The actions of the selected fourth seat use **only its own pair**; other seats continue their publicly agreed maps.

These inequalities are within-opening conditional expectations. **No inequality compares A_Rebalanced(H_Rebalanced) against A_Book(H_Book)**, because the opening histories and induced posterior distributions are different. There is no pointwise dominance on physical deals and no proof of global strategic optimality.

## Implementation invariants and scope

- The general-purpose functions public_three_plan, best_public_nomination and public_best_fourth accept an optional opening policy and default to the original BookSix. The new strategy passes the same **stable RebalancedSix instance** throughout, preventing cache identity fragmentation and misconditioned previous-action likelihoods.
- The fallback/public fourth-seat nominee must be computed from the **currently selected three-seat team's identities**, not imported blindly from the BookSix policy's separate selected trio.
- Every full allocation is counted with binomial physical multiplicities, and the denominator is checked independently against the earlier public three-seat posterior's mass.
- Duplicate-only private pairs have only one legal distinct choice in a one-card game; no optimization should create a nonexistent action.
- All real decisions receive only own remaining hand, target, history and player index. Global hands appear only in **evaluation** code and the unplayable omniscient oracle.
- For the 4/5/6 STANDARD game engine, unequal initial hand sizes and players becoming inactive remain part of the canonical game; the six-player endgame happens after three rounds, when every seat has two cards.

## Experimental status, December 3, 2026

Two development cohorts (101700000 and 101800000, 60 paired deals each) found opening-aware four-seat wins 10 and 10, versus three-seat wins 10 and 7, BookSix BestValueFourthSix wins 17 and 13. The paired four-versus-three improvement was +3/120 = +2.5 points, with a 95% approximate normal half-width of 2.805 points. The exact expected-value fourth-seat gain was respectively +0.663646 and +1.339708 points over each cohort's selected opening-aware trio; this is a model-based diagnostic, not a standalone held-out estimate. Both outcomes are consistent with the conditional theorem, but the empirical claim is **not** independently established.

An independently constructed, paired 40,000-deal omniscient upper-bound audit (101900000 and 102000000, 20,000 each) found 16,386 physically rescuable outcomes with RebalancedSix's opening, 16,248 with BookSix's opening. The difference of +138/40,000 = +0.345 points has approximate paired 95% half-width 0.631 points, inconclusive. This oracle is impossible as a legal human or computer player under private-hand restrictions.

**Research decision:** No new champion promotion. An additional 12,000-deal six-player confirmation would be premature because the candidate first needs stronger opening and coordination evidence; prioritize protocols changing the amount and usefulness of publicly revealed early information. Preserve separate four/five-player champion controls and continue independent holdouts for any promising challenger.
