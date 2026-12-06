# H197: Global all-seat private rank-one/rank-two claimant codebooks

**New extension beyond H192 unilateral, H193 exact two-seat and H195 randomized multi-seat screens.** We solve for **all FOUR, FIVE or SIX seats simultaneously**, each allowed every 8-bit private rule based on how many ones (1 or 2) and twos (0..3) their *own* hand contains. This is a FULL 2^(8n)-codebook policy space, represented by a globally solved mixed-INTEGER linear model rather than brute-force iteration or coordinate ascent. Players holding zero ones cannot claim; the unique holder of all three ones can always claim without collision and therefore is fixed to claim. These latter two choices are pointwise optimal and lose no generality.

For initial 30-card STANDARD physical deals, ranks 1 and 2 have three copies each. Enumerate every feasible joint seat occupancy vector (ones,twos), weighting it by product of binomial seat placements. Denominator exactly **C(30,3)C(27,3)=11,875,500**. Conditional singleton indicators are polynomials in binary private table choices: three ones on one seat gives 1; topology 2+1 gives x+y−2xy; topology 1+1+1 gives x+y+z−2xy−2xz−2yz+3xyz. All auxiliary pair and triple monomials get exact binary AND linearizations. A mixed-integer branch-and-bound optimizer then solves all joint codebooks, while a **separate** direct world enumerator from H193 checks every returned optimal binary policy and polynomial expansion.

| STANDARD | Initial physical world types | Decision bits (all seats) | Linearized variables | Exact objective best / 11,875,500 | First-round singleton chance |
|---|---:|---:|---:|---:|---:|
| FOUR, capacities 8/8/7/7 | 400 | 32 | 292 | **9,090,900** | **76.5517%** |
| FIVE, capacities 6 each | 1,225 | 40 | 540 | **8,295,300** | **69.8522%** |
| SIX, capacities 5 each | 3,130 | 48 | 898 | **7,488,000** | **63.0542%** |

All three optimum masses **equal the preexisting H186 simple own-one-count charter**, even when every player may coordinate an arbitrary nonlinear table based on their private rank-two count. Initial independent local solves on Python with SciPy 1.17.0 reported **0 solver mixed-integer optimality gap**, equal primal and dual masses, and independent integer world-enumeration matches in every count. Independent GitHub **all four jobs PASS** [completed run](https://github.com/udeudeude/solving-count-to-10/actions/runs/47703663792), including 3 original-engine skeptical tests plus all three count-specific globally optimal mixed-integer solves. One earlier test-only legal fallback error was transparently corrected in commit [2e682aac](https://github.com/udeudeude/solving-count-to-10/commit/2e682aac07a3d32d165553279d5e7687370d49ed); the exact objective, solver code and physical first-round decision bits did not change. Direct independent score, dual bound, binary integrality, original game replay all verified.

## Scope and rigor

This is **global computer-assisted discrete optimization for the stated restricted first-round leader-election information class**, not proof of optimal complete Count-to-10 victory strategy. It goes beyond H193's two-seat local optimum and H195's 40 restarts, by simultaneously representing all seats and all their full conditional bits. Mixed-integer linearization is mathematically exact for binary decisions. The certificate of optimality from a floating-point mixed-integer solver is **numerical** (unit-integer objective and dual gap tightly below 1), rather than a hand-checkable exact rational proof; independently check exact integer primal scores and source engine. Do not call the numerical certificate a formally verified rational proof.

This objective only asks whether **exactly one rank-one card is played in the FIRST round**, so does not account for rank preservation, future collisions, full-game private Bayesian coordination, or ultimate actual team victory. FOUR H189, FIVE H188 and SIX H126 remain true-game verified champions. No 3-player computation. The rank-two ancillary signal may support alternative equally good codebooks, particularly SIX, but no codebook can improve this restricted first-round singleton score (within the solver's numerical certificate).

## Unorthodox hypotheses ledger

- **H197-A, rejected within the exact finite model:** three or more coordinated players can secretly correlate their actions via private rank-two counts to escape H186's basin and improve first-round unique leader election. Globally solved for all three counts, zero improvements.
- **H197-B, supported:** apparently elaborate private-information correlated codebooks can be globally *equal* to a simple rank-one-count charter. SIX has nontrivial neutral solutions involving a contingent rank-two bit.
- **H197-C, open:** complex private correlating codes may help ACTUAL SIX complete-game wins by signaling information or preserving crucial ranks, even though no such codes improve rank-one singleton chance. Optimize actual terminal conversion, not this surrogate.

Reproduce: `python -m pip install numpy==2.3.5 scipy==1.17.0`; `python -m unittest -v test_h197_global_rank_two`; `python h197_global_rank_two.py 4`, similarly 5 and 6. [Source](h197_global_rank_two.py), [skeptic](test_h197_global_rank_two.py), [dedicated workflow](.github/workflows/h197-global-rank-two.yml). An independent fresh SIX actual-game experiment H196 remains separately underway, and no new champion promotion is implied.


## Completed independent verification (2026-12-06)

[H197 all four passing GitHub jobs](https://github.com/udeudeude/solving-count-to-10/actions/runs/47703663792): FOUR 400 classes/292 model variables/860 constraints, FIVE 1225/540/1700, SIX 3130/898/2950. Each objective matched H186 with solver primal and dual equal to integer score and zero reported mixed-integer gap. Source tests verify polynomial expansion across independent original-deal enumerator, binary global solutions, one-card game replay and FOUR unequal hands. The first source test failed due a late-hand fallback error when only a rank-one card remains; corrected the skeptical test legal fallback without changing first-round actions or underlying theorem. Full separate all-repository suite is not part of this four-job focused verification.
