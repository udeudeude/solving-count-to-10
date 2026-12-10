# H362: exact first-four-rank noninterference, and the rank-five-versus-cycle confound

**9 December 2026. INDEPENDENT SOURCE VERIFIED:** All H362 source skeptical jobs passed, including [the final verified workflow run](https://github.com/udeudeude/solving-count-to-10/actions/runs/48430435767). Original 30-card, SIX five-card-private-hand game. [Executable exhaustive audit](h362_rank_five_noninterference.py) · [independent skeptic](test_h362_rank_five_noninterference.py) · [source verification](https://github.com/udeudeude/solving-count-to-10/actions/workflows/h362-rank-five-noninterference.yml). Source workflow status must be checked before claiming GitHub verification. Independent local plain-Python reconstruction of the exact rules already reproduced the counts below. These are exact *first-turn* physical distribution results, NOT later-round winning probabilities.

## Pointwise theorem: changing the high-rank codebook cannot change first-four progress

Take two ACTUAL playable source openings: [H358 idle_cycle5](h358_real_six_rank_four.py) and [H360 chain](h360_five_rank_full_cover_six.py). The first has a public/private certificate charter for ranks1–4; the second extends it through rank5, with additional high-rank fallback changes.

**For every legal original physical 30-card SIX deal, each seat chooses exactly the same rank in 1–4 under both openings, or chooses a rank above 4 under both.** Consequently, the complete simultaneous first-row count through ranks1..4 is **IDENTICAL pointwise for every deal**, not merely equal in expectation or in sampled 600-game cohorts.

**Proof:** Both source policies examine rank1 authorization first (rank1 nominee seat0 or own two-copy certificate). If available they choose 1. Otherwise both select the smallest authorized rank among 2,3,4 under the same fixed nominee seats1, (2,3), and4, supplemented by own at-least-two-copy certificates. When none of these lower ranks are authorized, both choose only ranks5..10. Adding rank5 authorization cannot change any rank1..4 decision. Simultaneous play counts for ranks1..4 are therefore pointwise equal. Independently exhaust all physically possible five-card private rank-multisets (each rank at most three original copies), for all SIX seats, to validate the argument.

## Unexpected caveat: H360 does NOT isolate the rank5 cover

It would be tempting to say H360's **122/600 legal wins** versus H358 idle's **98/600** on the same [H360 verified source deals](H360_COMPLETED_RESULTS.md) prove rank5 permission improves victories. That conclusion is invalid: the first-row **high-card cycle** also changed. H358 selects high rank with `(rank-5-seat)%6` among ranks>=5; H360 instead uses `(rank-6-seat)%5` among ranks>=6 whenever no protected rank is authorized. Thus the entire high-card choice changes, even on private hands containing NO rank5. The paired 66 rescues/42 regressions, exact p=.0264, is **not a causal rank5-cover estimate**, and does not satisfy a preregistered multiarm champion gate.

To quantify this confound, construct a *counterfactual first-row bridge*: use the old rank1..4 charter and the **new modulo-five high-card cycle** on unprotected ranks>=5 (including unguarded rank5). The bridge is a deterministic own-hand-only first-row function; it is not asserted to be a full-game candidate or a causal decomposition.

An exact physical initial-hand marginal for each seat gives an original rank-multiset `h` weight equal to the product of `choose(3, h[r])` over all ten ranks, denominator `choose(30,5)=142,506`. Exhaustive seat-by-seat counts:

| Seat | H358 → H360 changes (physical-weight numerator /142,506) |
|---|---:|
| 0 | 26,100 |
| 1 | 34,830 |
| 2 | 34,986 |
| 3 | 36,096 |
| 4 | 39,051 |
| 5 | 50,205 |
| **Sum** | **221,268** |

Thus H358 to H360 changes an **expected 221,268/142,506 = 1.552693 seat actions per original six-player first row**. The affected actions are ALL ranks5..10; count through rank4 remains invariant.

With the explicit bridge, exact expected changed-seat numerators per original deal (common denominator142,506):

- **Old H358 → cycle-only bridge:** 254,616 (expected **1.786704** seat actions).
- **Cycle-only bridge → full protected H360:** 112,593 (expected **0.790093** seat actions).
- **Old H358 → full H360:** 221,268 (expected **1.552693** seat actions).

These are NOT additive because changing cyclic selection and changing rank5 permissions can cancel or interact on the same private hand. They establish that the two source openings differ materially in HIGH-RANK CHOICE even though their first-four progress is perfectly identical. Changing the high-card cycle is a larger independent perturbation than the 5-permission filter alone.

An independent directly coded, self-contained original multivariate-hypergeometric enumeration (not calling H358/H360 source code) calculated the same six seat totals and all three aggregate numerator sums. Repo [H362 source](h362_rank_five_noninterference.py) repeats using the real action policies, while skeptical tests reconstruct the protected-permission table independently.

## Consequence for theory-to-victory design

Pointwise equality of the first-four count metric rules out immediate rank1..4 counting as an explanation for H358 vs H360 game differences. **It does NOT establish that rank5 safety caused the 24-game difference.** To determine this, run a future original-deck, separately posterior-conditioned full-game bridge arm that changes ONLY the high-rank rotation while holding the other charter fixed, and a rank5-only permission arm holding cyclic choice constant. Avoid unregistered posthoc claim that one component is better.

This is a stronger *discriminating* result than another proxy-optimization experiment: two whole-game protocols differing in 1.55 first-row seat actions per deal can have exactly the same first-four counting event. Continued full-game experiments must separately vary the rank5 permission and high-card cycle to locate the source of genuine downstream effects. FOUR/FIVE's charts and hand sizes require their own analogous tests, not blind transplant.
