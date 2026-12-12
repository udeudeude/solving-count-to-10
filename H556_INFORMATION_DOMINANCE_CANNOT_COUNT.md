# H556: independently tested information-versus-playability counterexample, original 4/5/6 masks, and completed H548/H549 audit

Research: December 11, 2026 Eastern. Priority exclusively FOUR/FIVE/SIX one-card STANDARD; THREE untouched. **Source-level local computation completed; H554/H555 GitHub multi-job independent verification is not claimed until all five jobs pass.** All work uses new non-championship development seeds except retrospective H549. No strategy promotion.

## A. Close H548 independent complete-game audit

[H548 3/3 independently implemented skeptical/physical mirror jobs PASS](https://github.com/udeudeude/solving-count-to-10/actions/runs/48912970431), including both 300-original SIX blocks. Independent source physical replays confirm H546's 600 actual complete-game winners: qualified H196 **156**, changed H546 policy with correctly conditioned fourth-round posterior **146**, same changed opening with weak continuation **45**. These were already reported by H551 and are not new victories.

## B. Close H549 survival conversion, with original physical 600-game replays

[H549 3/3 source and skeptic jobs PASS](https://github.com/udeudeude/solving-count-to-10/actions/runs/48913105834). All 600 previously archived H546 same-deal original physical games were reexamined; NO new deal or untouched holdout. The earliest round that publicly exhausts all three copies of some still-needed rank:

| Fatal-round classification | H196 incumbent | H546 safer opener |
|---|---:|---:|
| Round 1 | 61 | **17** |
| Round 2 | 139 | 145 |
| Round 3 | 138 | 161 |
| Round 4 | 87 | 110 |
| Round 5 | 19 | 21 |
| Successful complete games | **156** | 146 |

Both FIVE and SIX spend all 30 cards after unsuccessful games, so all unsuccessful SIX games necessarily end in public exhaustion. That *terminal necessity* was independently proved in the preexisting H553 theorem; the informative measurement here is **which round first causes irreversibility**, not merely whether it eventually occurs.

Matched FIRST-round categories and true subsequent whole-game outcomes:

| Same-deal first-round category | Games | H196 wins | H546 wins |
|---|---:|---:|---:|
| H546 prevents H196 first-round fatal exhaustion | 58 | 0 | **12** |
| H546 newly causes first-round fatal exhaustion | 14 | **5** | 0 |
| Neither opener fatal | 525 | **151** | 134 |
| Both openers fatal | 3 | 0 | 0 |

The full-game difference decomposes **+12 - 5 - 17 = -10** victories. Of the 58 first-row fatal openings saved, **46 still failed later**. Thus improved stock survival has genuine but modest convertible option value; the larger setback is the 17-win shortfall in the 525 games where *both* openings remain feasible. This is exploratory stratification, not a causal determination of which subsequent decision to change. The cohorts independently showed 23 and 35 preventions, converting to 5 and 7 victories respectively. First-fatal deaths shift into rounds 3 and 4.

## C. H554 exact independently reconstructed rank-four information geometry

[Source](h554_independent_rank4_zonotope.py) enumerates EVERY legal private physical rank multiset of sizes 8/7 (FOUR), 6 (FIVE), 5 (SIX), weighting each by the product of binomial(3,multiplicity) and checking the full binomial(30,hand size) denominator. It independently reproduces H550's mean probability of retaining at least one private rank-4 card and the Shannon mutual information between own publicly played card and own subsequent possession of rank 4. Explicitly enumerates ALL **16, 32, 64** role masks for FOUR/FIVE/SIX.

**Exact theorem for this single-seat marginal family:** Because each mask bit changes only one publicly identified seat's own first action, both *mean* retention and *mean* mutual information are affine sums of seat-specific changes. The entire mask frontier is a finite Minkowski sum of two-point seat segments, verified numerically for all 112 physical role charts. This does not imply joint-team entropy is affine.

A notable FOUR counterexample: risk mask 5 has mean private rank4 retention **43.88395%** and mutual information **0.07290936 bits**; mask 11 simultaneously dominates these two marginal objectives at **51.29998%** and **0.07480244 bits**. FIVE risk mask3 and SIX risk mask7 have no strict dominator on these two metrics. There are only **16, 10, 7 distinct coordinate pairs** across all 16/32/64 masks respectively; SIX masks with the same number of rank-4 claimants have exactly identical one-seat *averages*.

## D. H555 tested whether superior/equal marginal information predicts better real coordination

[Original-deck code](h555_joint_mask_original.py) and [skeptical independent crosschecks](test_h554_h555_joint_information.py) evaluate 3,000 first-opening physical deals for DISCOVERY and 3,000 disjoint VALIDATION deals for each of FOUR/FIVE/SIX: **18,000 newly shuffled legal original 30-card deals in total**. FOUR precommitted mask11 vs risk mask5 from exact marginal dominance. FIVE chooses among six risk-information-equal 2-of-4 seat masks using ONLY discovery; SIX among twenty equal-marginal 3-of-6 masks. The selection score is first-four-rank opening completions minus twice publicly fatal necessary-rank exhaustion, ties broken deterministically. Both physical deal blocks use seeded original Python Random shuffle, strided physical deal, one simultaneously chosen card per seat; cards remain privately held by live choosing seat. The evaluation scorer alone sees all first-round moves. No postdeal communication or private leak.

| Original STANDARD | Discovery risk first 4 | Discovery selected first 4 | Validation risk first 4 | Validation selected first 4 | Validation fatal risk / selected |
|---|---:|---:|---:|---:|---:|
| FOUR mask5 vs exact-info-dominator **mask11** | 451/3,000 | **0/3,000** | 465/3,000 | **0/3,000** | 1 / 2 |
| FIVE mask3 vs discovery-selected **mask3** | 313/3,000 | 313/3,000 | 321/3,000 | 321/3,000 | 15 / 15 |
| SIX mask7 vs discovery-selected **mask19** | 321/3,000 | 321/3,000 | 320/3,000 | 319/3,000 | 90 / 89 |

FOUR validation mask11 versus mask5: **0 paired improvements, 465 regressions**, exact p = **2.0993e-140**. This can be established **without any simulation**: if the opening counts 1,2,3 uniquely, then FOUR's seat 2 must play rank4; mask11 gives seat2 no low-rank responsibility and its fallback can never pick 4 from a seven-card hand (it either chooses a rank >=5 or has at least one smaller rank since there are only three 4s). Therefore its first round can **never count through 4**. Physical validation seed **20412241006**: risk mask5 public cards (1,3,4,2) count through 4; mask11 (1,3,9,2) stalls at 4. Thus marginal domination gives **zero** predictive guarantee of ability to count in concert.

SIX validation mask19 versus mask7: **107 paired improvements, 108 regressions**, exact p = **1**. Its development-stage risk reduction did not generalize. Another example of joint dependency absent from equal marginal one-seat information: FIVE validation seed **20412251000** risk mask3 cards (1,9,9,3,2) counts only through 3, while equal-information mask12 cards (1,9,4,3,2) counts through 4. Conversely other deals favor mask3; its aggregate discovery through4 313 versus mask12 247.

**Interpretation:** A player's publicly played number is not a free signal; it is also the physical operation the team must coordinate. Mean marginal information and card conservation are insufficient objectives. Any future protocol optimizer should value the **joint publicly attributable action's causal counting sequence**, after which it can consider residual inventory and Bayesian inference. This is an exact FOUR impossibility proof, a restricted exact information theorem, and empirical original-deck opening outcomes respectively, not proof of whole-game optimality.

[H554/H555 five-job Github verification workflow](https://github.com/udeudeude/solving-count-to-10/actions/workflows/h554-h555-marginal-vs-joint.yml), initially queued. GitHub Actions job status is a separate audit gate; do not present as passed prematurely. Championship champions FOUR H384, FIVE H398, SIX H196 remain. No virgin holdouts consumed. The December 2-8 pilot is assessed only by contemporaneous outcomes.

**Next research choice:** H549 strongly suggests redesigning SECOND/THIRD SIX rounds under a single changed-policy likelihood, not choosing opening masks from rank-retention/information alone. Need a legal team-wide joint action objective and a fresh prospective complete-game trial for all priority player counts, with strict matched blocks and independent physical audit before holdout qualification.
