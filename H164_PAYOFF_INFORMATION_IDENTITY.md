# H164 payoff-relevant ambiguity: exact fixed-team identity

**Scope:** SIX STANDARD, after three simultaneous attributable one-card rounds, with exactly two residual cards per player. This is a mathematical identity for any finite physically supported original-deal posterior, not an empirical claim about which opening is best.

Let P be the fixed, publicly agreed six-seat fourth-round contingent action tables. Choose a seat i and a possible observed own residual pair (a,b), a<b. Condition on the prior public history and this own pair. Hold the other five seats' fourth-round choices to their fixed P lookups. The fifth round has one forced card per seat. For every compatible complete hypothetical rank-world w, let u_a(w) and u_b(w) be exact binary whole-game victory outcomes when i plays a or b, respectively. The posterior weight m(w) is the original thirty-card labeled allocation multiplicity, not the number of residual shuffles.

Partition the total *unnormalized* conditional posterior mass into:
- W: worlds where u_a=u_b=1.
- L: worlds where u_a=u_b=0.
- A: worlds where u_a=1, u_b=0.
- B: worlds where u_a=0, u_b=1.

All four masses are nonnegative integers. A seat with only its own pair and public record can achieve winning mass W+max(A,B) by selecting the better of a,b. An impossible hypothetical seat that additionally sees all other players' unplayed cards could achieve W+A+B. Their difference is therefore **min(A,B)**, exactly. It vanishes if no compatible opponent allocation reverses which action wins. Ordinary Shannon entropy can be large while min(A,B)=0.

For the actually frozen choice a, local Bayesian regret is max(A,B)-A = B-min(A,B). For frozen b it is A-min(A,B). This regret is nonnegative even if coordinate ascent has not reached a local fixed point. Summing min(A,B), regrets, and A+B over all own-pair observations and all six seats, then dividing by six times the public posterior total integer mass, gives the exact expected one-seat information tax, best-response regret, and pivotality probability (as fractions) under a uniformly randomly selected seat. By nonnegativity, 0 <= tax <= pivotality/2. A conflict is present precisely when A>0 and B>0, although it may arise from many different world assignments.

The independent H164 posterior enumerator recomputes every compatible original rank-world mass and the actual current-plan expected victory mass. It must agree exactly with independently implemented H122/H155 public conditional-planner mass and score. Thus a disagreement is a hard test failure, not an uncertainty band.

**Limits.** This is the value of *one seat* receiving information that game rules prohibit, with other teammates' choices fixed. It is NOT a legal protocol, not a teamwide omniscient ceiling, and not the causal effect of a changed opening. For differing opening protocols, physical residual-rank geometry, posterior support, and other teammates' tables also differ. Cross-protocol paired comparisons on new original deals are empirical and require sample uncertainty. Successful reduction of this information tax would only identify a promising design target. Real strategy improvements still require original-engine complete-game matched tests and an untouched independent holdout before promotion.


## Counterexample: ordinary hand entropy can fall while decision ambiguity rises

Consider a toy *single-seat decision* with two choices, all teammates' choices fixed. Model X has four equally likely opponent configurations, all favoring the first card. Its Shannon uncertainty is 2 bits, yet A=4, B=0 in unit integer weights, so its payoff-relevant information tax is exactly zero. Model Y has only two equally likely opponent configurations, one favoring each card. Its Shannon uncertainty is 1 bit, yet A=B=1, so the value of illicit perfect opponent knowledge is 1/2 of the conditional winning probability. Thus the protocol with **one less bit of opponent uncertainty has one-half greater information value**. This is an exact toy counterexample to any monotonic entropy-to-decision-loss inference; it is not a claim that either model describes a real Count to 10 public prefix. The H164 physical-posterior census determines which pattern, if either, appears for H126/H155.
