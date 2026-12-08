# H249: one-sided pulse weakly dominates paired erasure in a narrowly defined immediate physical cost

**Proved mathematical claim**, not a claim of higher whole-game victories. All FOUR/FIVE/SIX STANDARD residual hand sizes after the first counting round are at least four cards; exactly two copies each of ranks 1 and 2 remain whenever initial public target reaches 3 or higher.

Let t>=3 be the public target, h the sender's own residual cards, and a its unmodified incumbent move. Let B mean the sender itself has t. Compare two privately executable public conventions:

* H247 full-bit channel: when holding 1 and 2, choose obsolete 1 if B false and obsolete 2 if B true. Otherwise keep a if a>=3, or forcibly choose some card >=3 (H247 chooses the smallest).
* H249 one-sided pulse: play obsolete 1 when B true and 1 held. Otherwise keep a unless a=1, in which case play an alternative obsolete rank if available or the smallest card other than 1.

**Theorem:** H249 never causes a replacement of an incumbent obsolete action a<t with a useful rank >=t in a private situation where H247 would NOT also cause such a replacement. Equivalently, the indicator of this narrowly defined forced-useful substitution for H249 is pointwise at most that for H247.

**Proof:** If H249 plays 1 or keeps a, the indicator is zero. The only remaining case is a=1, B false, and an alternate action is required. If another obsolete rank is held, H249 chooses it and the indicator is zero. If no alternative obsolete rank exists, the private hand contains only ones below t; in particular it lacks 2, hence is ineligible for H247's paired channel. H247 then replaces the incumbent a=1 with a rank >=3; because no rank 2 through t-1 is held, that replacement must be >=t. Thus every H249 forced-useful case is an H247 forced-useful case. QED.

The inequality can be strict. For instance at t=3, h={2,2,4,5}, B false and a=2: H249 keeps obsolete 2 while H247, lacking 1, must spend 4 or 5. The cost is not universally zero: h={1,1,4,5}, B false, a=1 forces both conventions to spend rank >=3. These are physically possible local original-deck residual multiset states.

**Independent exhaustive skepticism:** In 522,352 bounded own-hand/target/incumbent-action triples (target 3 through 10, residual hand sizes 4-7, at most two copies of 1/2 and three of every other rank), an implementation independent of H249/H247 calculated **4,194** H249 forced-useful cases and **15,996** H247 cases. In **11,802** triples the full-bit convention forces a useful card and the pulse does not; **zero** reverse exceptions. These counts are unweighted abstract bounded private states, not physical-deal probabilities, not game trajectories, and not victory estimates. The standalone reproducible script is h249_independent_dominance.py.

**Critical limit:** This is a one-round action-cost theorem with other seats and subsequent play unmodeled. H249 may suppress a helpful rank-1 original action or cause a different target advance; its positive messages are much less informative than a full bit. It is logically possible for H247 to win more actual games despite this one-sided resource-cost dominance. The prospective/observational original-deck FOUR/FIVE/SIX census is separately preregistered as H249_FROZEN_ONE_SIDED_PULSE_PROTOCOL.md. No champion promotion follows.
