# H277 verified independent local arithmetic (not whole-game victories)

8 December 2026: separate, dependency-free brute-force checker [h277_independent_bruteforce.py](h277_independent_bruteforce.py) executed in a local Python 3 container and printed:

```
H277_INDEPENDENT_BRUTE_FORCE_PASS 221616 independent subset and submodularity identities; 3 counts x 81 posteriors x 6 collision prices; exact phase checkpoints
```

The checker independently enumerated FOUR/FIVE/SIX public claimant subsets (16/32/64), 81 distinct joint holder distributions per count including one physical-slot distribution and 80 synthetically correlated posterior distributions, six collision prices (0, 0.5, 0.7, 1, 2, 3). It cross-checked a direct physical-play scoring algorithm against the graph-cut formula for every case, and verified all eligible second-difference equations. It also checked all nine count/penalty exact uniform-capacity optimum scores. These are **221,616 exact arithmetic identities**, not 221,616 physical games, and not simulations of sequential full-game strategy. Independent GitHub verification jobs are separately registered; do not claim those jobs passed until their run conclusions are inspected.

The theorem says the public two-copy claimant problem reduces at zero collision penalty to weighted MAX-CUT, and at positive penalty is a nonmonotone submodular quadratic objective. This provides a rigorously testable method to elect arbitrary-size publicly recognizable claimant subsets. Practical win value remains unknown because neither the conditioned joint posterior nor the downstream opportunity cost of playing target is established by this local theorem. See [full theorem](H277_MAXCUT_CLAIMANT_THEOREM.md).
