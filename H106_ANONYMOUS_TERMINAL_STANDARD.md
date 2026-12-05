# H106: exact anonymous two-round prediction, deliberately misspecified

Research date: 2026-12-05. Primary targets ONLY: FOUR/FIVE/SIX one-card STANDARD; no changes to THREE two-distinct-card variant.

## Theorem: exact hypergeometric continuation under exchangeable opponent play

At the start of the final two rounds, let `t` be the current target, `c_v=3-seen_v` the publicly surviving counts and `h_v` the focal player's PRIVATE hand counts. Let `q_v=c_v-h_v`. Consider the deliberately simplified model in which surviving exterior physical card copies are placed exchangeably among the other players' slots, and each opponent chooses a uniformly random one of their physical cards for the penultimate round.

The rank-count vector `k` of the other `n-1` plays has EXACT multivariate hypergeometric mass

`P(k) = product_v C(q_v,k_v) / C(sum_v q_v,n-1)`, for `sum_v k_v=n-1`.

Proof: conditioned on a set of one randomly selected slot per other active player, exchangeable placement makes those slots a uniformly selected subset of the exterior physical positions. The count of labeled-copy subsets with observed rank multiplicities is `product C(q_v,k_v)`. No equal-hand-size assumption is needed.

For each focal action rank `a`, let `f=k+e_a` and `l=c-f`; let `A(t,z)` repeatedly increase `t` while the play-count for its current rank is exactly one. All residual `l` cards are compulsory in the last round. Consequently the **exact MODEL expected-winning numerator** is

`S(a)=sum_k product_v C(q_v,k_v) * 1{A(A(t,f),l)>10}`.

For FOUR the true terminal active-seat capacities are **4+2**, because seats 2 and 3 have only one card after round 6; FIVE is 5+5 and SIX 6+6. The model preserves these sizes. A separate labeled-copy `combinations()` enumerator verified every candidate card and exact denominator on **20 physically generated reachable states for EACH of 4/5/6**, 60 in total, locally. Dedicated original-engine tests are also committed.

**Crucial limitation:** Past publicly attributable actions of a deterministic champion are informative about the opponents' hidden hands. Their present actions are NOT exchangeable random cards. H106's weighted predictions are mathematically exact **under a knowingly wrong posterior**, and do not imply actual expected-winning superiority, a no-regression property, or a solution to distributed coordination. This is a controlled ablation, not a new Bayes-optimal strategy.

## Why this is an interesting counter-model

H100's target-only permission strategies lost because they attacked the wrong rank and ignored future coordination. H106 directly scores the **entire compulsory final-two-round continuation**, with zero omniscient card access. It tests whether the predictive value of the aggregate physical deck alone compensates for the absent policy-conditioned posterior. It also tests whether *joint action congestion* makes all-seat self-optimization worse than a single designated optimizer. If it loses, the failure distinguishes at least some value of conditioning/coordination from mere full-continuation foresight.

All five H106 challengers preserve every opening play of each current champion. In the penultimate round: optimize **all seats**, **seat zero only**, **public target nominee only**, **all seats with 10-percentage-point modeled gain threshold**, or **all seats only when incumbent has zero modeled score**. Each computes from own cards and public history; no revelations, postdeal chat or oracle labels. The final round is forced; no uncalibrated Bayesian decision is needed after an H106 change.

## Frozen independent DEVELOPMENT physical comparisons

| Variant | Cohort A | Cohort B | Total | Established champion |
| --- | --- | --- | ---: | --- |
| FOUR | start 911400000, 750 deals | start 912400000, 750 | 1,500 | FrontierRiskTax |
| FIVE | start 911500000, 350 | start 912500000, 350 | 700 | PublicTeamFive best3/shield |
| SIX | start 911600000, 750 | start 912600000, 750 | 1,500 | protected shield |

Each arm uses the same physical deal seeds, actual `game.play(...,cards_per_turn=1)` and independent original-source replay for audited games. Record win counts, paired rescues, regressions and witnesses. These are **exploratory**, no outcomes yet; freezing a challenger for untouched holdouts requires a completed positive discovery and separate preregistration. Do not promote from these cohorts.

## Unorthodox falsifiable hypotheses

- **H106:** The deliberately wrong but numerically exact *anonymous* predictor may beat a complex policy-conditioned champion via superior resistance to misspecified joint planning. This is speculation, NOT a consequence of the theorem.
- **H107:** Optimizing the same independent anonymous objective at every seat may generate a congestion-game tragedy; selecting one public designated optimizer could do better.
- **H108:** A good SIX continuation must combine policy-conditioned posterior and joint contingent optimization. Factorially separate these two features before further protocol search.
- **H109:** An action with zero probability under this random-opponent model could nevertheless be uniquely successful against the highly structured deterministic opponent champion. Locate real counterexample deals if H106 is rejected.

Epistemic categories: **PROVED** model combinatorics; **INDEPENDENTLY LOCAL-CHECKED** 60 physical states; **NOT YET REPLICATED** full game effects; **UNPROVED** actual posterior correctness, nonregression, human playability. Original one-card engine remains unchanged.
