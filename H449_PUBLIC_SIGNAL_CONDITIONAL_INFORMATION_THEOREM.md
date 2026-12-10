# H449: A useful public predictor can contain exactly zero NEW information

2026-12-10. A counterintuitive but elementary information-theoretic limitation of the H444/H445 public surplus signal.

## Exact theorem

Let `P` denote a complete legal publicly attributable history and publicly known current counting target; `H` the vector of other players' unplayed cards, with *any* underlying legal original-deck distribution; `X` the observer's own hand; and `S=f(P)` the H444 public surplus `Σ_{v>=target} max(0,2-publicly_played_copies(v))`.

For every feasible public history with positive probability,

**Pr(H | P, X, S) = Pr(H | P, X)**

and therefore **I(H; S | P, X)=0**, exactly. A public surrogate derived deterministically from full existing public information cannot sharpen that public-history-conditioned posterior, even if S has an exceptionally strong marginal association with team success. Likewise a strategy that may consult (X,P,S) has an exactly equivalent strategy consulting only (X,P): compute f(P) internally and choose the same action.

### Proof

Conditioning on `P=p` already makes `S=f(p)` certain. Thus `Pr(S=f(p)|H,P=p,X)=Pr(S=f(p)|P=p,X)=1` on support, so Bayes conditioning cannot change any private-hand likelihood ratio. Conditional mutual information is the expected logarithm of that ratio, hence exactly zero. Any S-augmented action mapping `π(X,P,S)` can be replaced pointwise by `π'(X,P)=π(X,P,f(P))`.

This theorem holds for FOUR, FIVE, SIX, unequal hand sizes and all legal simultaneously revealed attributed plays, regardless of the policy that generated the history. It does not depend on samples or a correctly specified shuffle prior and does not grant access to actual opponents' cards.

## Consequence for future *playable* research

The [H445 prospective association](H448_COMPLETED_PUBLIC_SURPLUS_RESULTS.md) and [H446 physical filler conservation](H446_PUBLIC_SURPLUS_FILLER_CONSERVATION_THEOREM.md) remain useful: they identify a possibly illuminating SUMMARY OF PUBLIC HISTORY, not a NEW information channel. In a fully rational unconstrained joint planner already conditioning on complete P and X, appending S as an extra observation cannot improve the optimum achievable victory rate. Do not present it as improving the correctness of the H196 original-deck posterior.

**Important limitation:** S can still improve a *bounded* or *miscalibrated* solver's performance by feature compression, changing its search priorities, reducing approximation error or serving as a memorable pre-agreed human protocol. It can also redirect actual public play to create different future information or conserve obsolete fillers; those are genuinely different action policies, and the theorem says nothing about their success. Such proposals require legal actual-game paired original-deck trials, not just demonstrations of predictive correlation.

This is a PROOF about information, not a negative empirical study of any public-S-dependent action change. [H433 and H436](H436_PUBLIC_RANK_CAPACITY_THEOREM.md) additionally show public rank counts need not determine private seat co-location. The historical pilot and qualified champions remain unchanged.
