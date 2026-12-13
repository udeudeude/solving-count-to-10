# H620–H621: public-history routing and exact finite-sample information ceiling

December 13, 2026. **Original one-card FOUR/FIVE/SIX only.** [Prospectively frozen H620 protocol](H620_FROZEN_PUBLIC_HISTORY_ROUTER.md) · [live legal policy and archived source experiment](h620_public_history_router.py) · [dedicated H620 original workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/49081933583).

## Design and methodological control

Train a deterministic policy router using *previously exposed* H609 FOUR (120) and H614 FIVE/SIX (400 each) original-deal training games. Every arm plays exactly its existing champion for all rows before the penultimate. Only the public prefix, never opponents' hidden cards, determines which complete legal terminal arm every player jointly applies. The six potential keys consist of three current-target bands and the public target-source seat parity, restricted to exactly one publicly spent copy. No communications after dealing. FOUR's alternate final-round policy uses H609's exact original-deal, **selected-arm-conditioned** Bayesian posterior. Candidate arms include baseline, H609 parity, and, for FIVE/SIX, H611 source-conditioned ownership plus H614 pooled and obsolete-only methods. Training router requires at least 12 deals/key, 2 paired rescues and 2 net wins to change policy. This rule, all seeds and evaluation cohorts were frozen *before* looking at new outcomes.

## Independent verified results so far

[H620 skeptical tests plus FOUR/FIVE original games: successful dedicated jobs](https://github.com/udeudeude/solving-count-to-10/actions/runs/49081933583). Both early count physical replay and one-card rules, particularly FOUR's seven-round limit, are independently checked. Exact literal source archives: [FOUR](H620_CAPTURED_ORIGINAL_FOUR.json), [FIVE](H620_CAPTURED_ORIGINAL_FIVE.json).

| Original STANDARD | Training games | Qualified champion training wins | Deployed nonchampion public keys | Fresh block A champion/router | Fresh block B champion/router |
| --- | ---: | ---: | ---: | ---: | ---: |
| FOUR H384 | 120 | 95 | **0** | **117/117** of 150 | **114/114** of 150 |
| FIVE H398 | 400 | 199 | **0** | **85/85** of 150 | **91/91** of 150 |
| SIX H196 | 400 | pending source verification | pending | pending | pending |

The FOUR and FIVE router deliberately never made a nonchampion selection; the zero paired change is a mathematically necessary consequence of the learned empty tables, not an independent replicate of a useful new action. No new champion or empirical improvement is claimed.

## New exact finite-sample theorem: six-key public router's maximal opportunity

Suppose a game reaches the eligible public prefix; the subsequent complete-game action arm is selected **solely** from its public key, with all seats applying that same arm. For a fixed finite set of deals and a fixed portfolio of pretested arms, let W(k,a) be the number of wins on those deals with key k when arm a is applied. Every deterministic table mapping k to a earns a total of sum over k of W(k,a(k)). Since each key is independently assignable, the exact maximum over **all** such tables is the sum over k of max over a of W(k,a). This bound is attained by one fixed deterministic public table on the same deals. The ineligible group is forced to the champion and contributes unchanged wins. There is no statistical assumption.

Crucially, this is an **in-sample empirical identity**, not a general upper bound on legal strategy victory, public conditioning, private types, alternative features, or future deals. Even an arbitrary in-sample table can overfit; it cannot see actual hands during play.

Applied to the independently archived H620 original training source, the result is:

| Variant and arm menu | Observed champion wins | Best *in-sample* any-six-key routing table | Gain |
| --- | ---: | ---: | ---: |
| FOUR, champion and 2 H609 modes, at most 3^6 public tables | 95/120 | **95/120** | **0** |
| FIVE, champion plus 5 challengers, at most 6^6 public tables | 199/400 | **200/400** | **+1** |
| SIX, champion plus 5 challengers | pending | pending | pending |

Independent exhaustive enumerations cover all 81 actually populated FOUR key choices and all **46,656** FIVE six-key arm choices, matching the factorized maximum. The FIVE maximal gain is exactly one extra victory, achieved only by routing target band 5–7 and odd public source seat to the H611 learned source arm; this subgroup had just 7 cases, and correctly failed H620's predefined 12-case/2-net-win evidence threshold. It is not a justified prospective improvement.

For contrast, the *illegal* H617 selector with perfect knowledge of each deal's final outcomes raised the same FIVE 400-deal H614 portfolio from 199 to 207 wins. The difference illustrates why finding a retrospectively winning arm is not enough: the tested lawful **coarse public history** identifies almost none of those opportunities without offsetting regressions. This conclusion is confined to six public features and the specified existing late-arm portfolio.

[H621 exact decomposition code](h621_exact_public_routing_envelope.py) · [exhaustive independent skeptical tests](test_h621_exact_public_routing_envelope.py).

## Verification and handoff

The previously pending H619 original FOUR counterfeited eighth-round count [verification job](https://github.com/udeudeude/solving-count-to-10/actions/runs/49077125814) has now completed successfully. H619 proves a false *schedule certificate*, not an unwinnable initial deal, and does not affect correctly run H384 legal results.

**SIX H620 original game job remained in progress** when this note was written; no outcomes from it are claimed. Once it completes, archive its literal original source, compute the independent 6^6 public-key envelope, inspect the six-player test for unintended private-data access or off-support likelihood, then report the verified complete three-variant result.

Next different research direction: early, publicly attributable signaling *via otherwise useful or obsolete card choices* that actually changes the information available to the team before penultimate, while preserving a fully policy-conditioned posterior. Do not simply broaden the late holder-permission mask and expect a gain. Original championship holdouts untouched, H384/H398/H196 remain; the historical December 2–8 seven-day pilot is not retroactively rescored, and three-player two-card work remains secondary.

## Exact public eligibility audit (H621 independent addition)

Only games with exactly one previously publicly spent current-target card admit any alternative H620 arm action. In the FOUR training sample, **36/120** games are eligible; the champion has **8 defeats among those 36** and **17 defeats among 84 ineligible games**. In FIVE, **76/400** games are eligible; the champion has **29 defeats among those 76**, while **172 defeats among 324 ineligible games** cannot possibly be changed by *any* arm in this restricted portfolio. These are exact source counts, **not probabilities of rescues**: most eligible defeats may still be unrecoverable by the available arms. They explain one severe coverage bottleneck in addition to the near-zero public-key aggregate advantage. [H621 code](h621_exact_public_routing_envelope.py) now independently verifies these quantities.

