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
| SIX H196 | 400 | 94 | **1** (`band1_source1` to H611 source) | **38/36** of 150 | **28/27** of 150 |

FOUR and FIVE selected no alternative arms and therefore produced exactly zero changed games, a controlled null. **SIX was the genuinely active test**: the public category target band 5-7 and odd source seat chose the H611 source-specific arm after training showed four rescues and two regressions on 28 exposed deals. On the 300 newly frozen deals, this arm was selected for 17 games and changed 13 actual transcripts. It rescued **one** H196 defeat but caused **four** regressions. H196 won **66/300** versus router **63/300**, both independent blocks negative (38 vs 36; 28 vs 27). Combined paired exact two-sided binomial p = **0.375**. The claimed training uplift (+2 wins) failed to generalize prospectively, with insufficient evidence of a population difference and certainly no champion promotion. [Complete literal verified SIX original cards and flags](H620_CAPTURED_ORIGINAL_SIX.json).

## New exact finite-sample theorem: six-key public router's maximal opportunity

Suppose a game reaches the eligible public prefix; the subsequent complete-game action arm is selected **solely** from its public key, with all seats applying that same arm. For a fixed finite set of deals and a fixed portfolio of pretested arms, let W(k,a) be the number of wins on those deals with key k when arm a is applied. Every deterministic table mapping k to a earns a total of sum over k of W(k,a(k)). Since each key is independently assignable, the exact maximum over **all** such tables is the sum over k of max over a of W(k,a). This bound is attained by one fixed deterministic public table on the same deals. The ineligible group is forced to the champion and contributes unchanged wins. There is no statistical assumption.

Crucially, this is an **in-sample empirical identity**, not a general upper bound on legal strategy victory, public conditioning, private types, alternative features, or future deals. Even an arbitrary in-sample table can overfit; it cannot see actual hands during play.

Applied to the independently archived H620 original training source, the result is:

| Variant and arm menu | Observed champion wins | Best *in-sample* any-six-key routing table | Gain |
| --- | ---: | ---: | ---: |
| FOUR, champion and 2 H609 modes, at most 3^6 public tables | 95/120 | **95/120** | **0** |
| FIVE, champion plus 5 challengers, at most 6^6 public tables | 199/400 | **200/400** | **+1** |
| SIX, champion plus 5 challengers, all 6^6 maps | 94/400 | **96/400** | **+2** |

Independent exhaustive enumerations cover all 81 actually populated FOUR key choices and all **46,656** FIVE and **46,656 SIX** six-key arm choices, matching the factorized maximum. The FIVE maximal gain is exactly one extra victory, achieved only by routing target band 5–7 and odd public source seat to the H611 learned source arm; this subgroup had just 7 cases and failed H620's predefined 12-case/2-net-win evidence threshold. SIX's maximum +2 on its earlier 400 training deals is attained by the **same source arm and public category** (28 cases, four rescues/two regressions). The router therefore used precisely the *in-sample optimal* SIX table, but lost three net wins on fresh paired deals. This is concrete evidence of feature-level overfitting, not proof that all source-aware late coordination is doomed. It is not a justified prospective improvement.

For contrast, the *illegal* H617 selector with perfect knowledge of each deal's final outcomes raised the same FIVE 400-deal H614 portfolio from 199 to 207 wins. The difference illustrates why finding a retrospectively winning arm is not enough: the tested lawful **coarse public history** identifies almost none of those opportunities without offsetting regressions. This conclusion is confined to six public features and the specified existing late-arm portfolio.

[H621 exact decomposition code](h621_exact_public_routing_envelope.py) · [exhaustive independent skeptical tests](test_h621_exact_public_routing_envelope.py).

## Verification and handoff

The previously pending H619 original FOUR counterfeited eighth-round count [verification job](https://github.com/udeudeude/solving-count-to-10/actions/runs/49077125814) has now completed successfully. H619 proves a false *schedule certificate*, not an unwinnable initial deal, and does not affect correctly run H384 legal results.

All **four** H620 source jobs completed successfully, including SIX's two original 150-deal complete-game physical replays and the independent 22-test skeptical suite ([verified job run](https://github.com/udeudeude/solving-count-to-10/actions/runs/49081933583)). Every 300-game test cohort was frozen independently of training before outcomes. [SIX full literal source archive](H620_CAPTURED_ORIGINAL_SIX.json). **All-count H621 independent original-source four-test suite has now PASSED** [GitHub run 49082463581](https://github.com/udeudeude/solving-count-to-10/actions/runs/49082463581), directly reading all three source archives, checking physical eligibility, and printing the exact FOUR95→95, FIVE199→200, SIX94→96 tables. [Literal passing H621 independent source archive](H621_CAPTURED_VERIFIED_SOURCE_ALL_STANDARD.json) · [separate independently exhaustive 81+46,656+46,656-map JavaScript results](H621_CAPTURED_EXACT_ALL_STANDARD.json). No new legal championship evidence.

Next different research direction: early, publicly attributable signaling *via otherwise useful or obsolete card choices* that actually changes the information available to the team before penultimate, while preserving a fully policy-conditioned posterior. Do not simply broaden the late holder-permission mask and expect a gain. Original championship holdouts untouched, H384/H398/H196 remain; the historical December 2–8 seven-day pilot is not retroactively rescored, and three-player two-card work remains secondary.

## Exact public eligibility audit (H621 independent addition)

Only games with exactly one previously publicly spent current-target card admit any alternative H620 arm action. In the FOUR training sample, **36/120** games are eligible; the champion has **8 defeats among those 36** and **17 defeats among 84 ineligible games**. In FIVE, **76/400** games are eligible; the champion has **29 defeats among those 76**, while **172 defeats among 324 ineligible games** cannot possibly be changed by *any* arm in this restricted portfolio. These are exact source counts, **not probabilities of rescues**: most eligible defeats may still be unrecoverable by the available arms. They explain one severe coverage bottleneck in addition to the near-zero public-key aggregate advantage. [H621 code](h621_exact_public_routing_envelope.py) now independently verifies these quantities.


## Additional original physical eligibility bottleneck, SIX

Of the 400 prior SIX training deals, **91** reach one of the eligible public keys; the remaining **309** use the forced champion arm. Of **306 H196 defeats**, **244 (79.7%)** lie in these ineligible games and hence cannot be rescued by *this particular restricted H620 late-arm router*, no matter how accurately its key-to-arm lookup is trained. Only **62** champion defeats are even eligible for alteration. These counts concern a fixed historical development sample and public key scheme, not all possible private-information strategies. Across FOUR/FIVE/SIX the ineligible champion defeats are respectively **17/25**, **172/201** and **244/306** in training. The reason for null is thus not only arm quality: this narrow feature seldom even triggers when losses occur.

## H622 selected complete discordance audit

[H622 preregistered retrospective forensic selection](H622_FROZEN_H620_SIX_DISCORDANT_FORENSICS.md) identifies ALL five outcome-discordant SIX H620 paired games directly from frozen 300 original winner flags, not cherry-picked examples. [Executable complete physical replay](h622_h620_six_discordant_forensics.py) and [skeptical tests](test_h622_h620_six_discordant_forensics.py) are submitted under [dedicated GitHub workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/49082699167); results must not be claimed before the original source jobs pass. This is a *retrospective mechanism audit*, not a new heldout strategy comparison.
