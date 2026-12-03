# Recurring Research Protocol (pilot v1)

Purpose: produce cumulative, independently verifiable advances toward solving Hunter's Count to 10. This protocol is experimental; revise it when evidence shows a better way.

## Research target: standard four-, five-, and six-player games (priority update, 2026-12-02)

The user prioritizes the **one-card-per-active-player variants with 4, 5, and 6 players**. Spend approximately 85-90% of research effort on these counts. Work on the special three-player two-card game only as a source of transferable concepts, not as the main optimization target. Keep separate champion policies, paired benchmarks, uncertainty estimates, and loss counterexamples for each player count.

The first independently sampled reference performances (10,000 deals per count, seeds 32000000-32009999) are 62.27% for 4, 29.68% for 5, and 11.80% for 6. Future challengers must beat these on **untouched** deal cohorts, not by tuning to this public benchmark. Respect the predeclared distinction between exploratory training, selection, independent validation, and skeptical replication.

## Session 18 handoff: four-player private plurality (2026-12-03)

The new lawful four-player `PluralityRescue()` in `plurality_rescue.py` conditionally overrides `reverse_four("all")`: from zero-indexed round 4 onward, play the current target when privately holding at least two copies. The target is not necessarily collision-free; this is a probabilistic improvement. Four untouched 20,000-deal paired cohorts show +0.1225 percentage points, approximate paired 95% interval +0.0369 to +0.2081, **one negative replication**, 562 regressed games. Preserve the former `reverse_four("all")` as a crucial ablation and human-executable option. The new strategy's observed 66.9125% on 80,000 different deals is not arithmetically comparable to the prior published 66.940% on older deals. See `RESEARCH_LOG.md`, session 18 for frozen seeds, complete sample and accelerated simulator parity.

**Next priority:** Allocate most substantive future research to the still poorly solved five- and six-player standard variants. A new Bayesian teammate for five should be evaluated against the **three-seat** baseline, with any posterior model correctly incorporating that teammate's previous choice. For six, pursue new opening-round/decentralized matching protocols, not more superficial phase-clock grids. Treat four-player plurality as an incremental refinement, not the central research problem. Regularly keep the strongest simple human strategy in the comparison set.

## Session 16 handoff: new four-player baseline (2026-12-03)

The empirically strongest four-player STANDARD protocol is now `reverse_four("all")` from `reverse_clock.py` (13,388/20,000 = 66.940% on new frozen paired cohorts), with `reverse_four("none")` the much simpler practical variant (13,326/20,000 = 66.630%). Both independently beat the former complex `PairFour` champion on identical new hands. Treat reverse ownership as a discovery, NOT a universal principle: five/six-player transfer controls were negative or inconclusive, and their current computational champions remain unchanged. Future four-player comparisons must include the reverse baselines, rather than only `FreeAbsence` or `PairFour`. The highest-value next extension is applying lawful common-public posterior endgame methods to the **new reverse opening**, verifying all prior-action likelihoods against that opening; do not silently reuse the old forward-history posterior. Reserve major effort for still-unsolved five- and six-player strategy discovery. Keep selection/training, holdout validation, and skeptical controls independent; do not replace these with raw point-estimate comparisons between different seed groups.

## Start of every session
1. Read README.md, this protocol, the latest research log, and relevant code/tests. Recover the exact rule variant under investigation.
2. Identify one consequential uncertainty or opportunity. Prefer work that changes what we know over cosmetic cleanup.
3. State a falsifiable hypothesis or concrete deliverable before acting. Do not confuse a plan with an experiment.

## Work
4. Execute substantial research: implement, test, derive, simulate, or critically inspect results. Use only each player's permitted information when evaluating playable strategies.
5. Compare against a fixed baseline on paired random deals where possible; report sample size, seed, effect size, and uncertainty. Keep official and variant results separate.
6. Perform a skeptical second pass: find a counterexample, test an alternative explanation, or attempt to falsify the claimed improvement.
7. Every fourth productive session, spend a bounded portion of effort on a genuinely different framing (e.g., signaling conventions, information theory, exact small-game solution, search over asymmetric roles). Do not abandon the main line merely for novelty.

## End of every session
8. Commit reproducible artifacts and tests when possible. Append a concise entry to RESEARCH_LOG.md: hypothesis, actions, results, failures, evidence, and next promising experiment.
9. Distinguish measured progress, negative results, and inconclusive activity. Never label a run successful solely because the scheduled task completed.
10. If blocked, record the specific blocker and pursue another useful avenue before ending. Never fabricate tests, commits, or results.

## Weekly review
Compare substantive results to the prior week's best. Identify repeated failures of judgment, prune ineffective instructions, and decide whether to continue, replace, or diversify the research approach.

## Seven-day pilot success criteria (revised for user priority)
- Correct one-card game models and independent public-history replay checks for 4, 5, and 6 players.
- Separately validated champion strategies for all three player counts, with paired seeds, uncertainty, regressions, and honest rule assumptions.
- A substantive mathematical or information-theoretic finding, ideally a rigorous bound relevant to the standard versions.
- At least one genuinely surprising strategy or falsified unorthodox hypothesis that changes subsequent work.
- Evaluate whether the hourly protocol improves *research outcomes* (verified breakthroughs, falsifications, rigor, and wasted work), not simply whether runs and commits occurred.

This protocol governs research methodology, not the game's rules. README.md remains the current rules summary; unresolved rules must be labeled unresolved.


## Pilot revision after exact-inference sessions (2026-12-02)

These revisions are hypotheses about better research process, not claims of causal superiority.

- **Mathematical dominance before training wins.** If a candidate is proved at least as good in expected objective under the tested model, do not reject it merely because a tiny exploratory sample favored a theoretically dominated threshold. Keep such a sample as a skeptical observation. The six-player 350-deal threshold search briefly selected a 5-point margin even though zero threshold was conditionally Bayes-optimal; two fresh 10,000-deal cohorts vindicated zero threshold. Explain precisely which model assumptions support the theorem.
- **Distinct mechanisms across player counts.** Reuse a mathematical idea, not necessarily its tactical policy: the exact endgame posterior is based on 12 possible allocations for 4 players, 2,520 for 5, and 113,400 for 6, with unequal hand sizes handled explicitly. Avoid treating a nominal parameter sweep as conceptual diversification.
- **Report computational and human costs.** Separate mathematical research champion from human-executable convention. A CPU-only improvement is an advance toward optimization, not automatically a recommended table procedure.
- **Test a limiting factor, not only a winner.** The six-player 5,000-deal Bayes-regret audit showed that in 2,434 of 4,181 flexible information states, neither candidate action could win against the other five fixed teammates. This motivates joint-policy design rather than indefinite single-seat refinement.
- **Pilot scorecard.** At the seven-day review compare new verified policy families and mathematical facts, reproducibility, falsified conjectures, and estimated computation/CI cost. Do not use number of commits, passing tests, or scheduled runs as sufficient success metrics. Treat repeated GitHub Actions work caused by minor test edits as overhead, not progress.


## Post-session-11 research reallocation: optimize the bottleneck, not an exhausted subproblem

- **Four players:** The shared-public-posterior two-seat seventh-round strategy won 66.11% on two independent 10,000-deal cohorts and recaptured 82.2% of the additional wins an omniscient planner could obtain by changing only the last two rounds. On identical cohorts that conditional ceiling was 66.61%. Future large gains must alter **one of the first six rounds**, rather than endlessly optimizing the almost-solved endgame. Continue searching for human-compressible versions separately.
- **Five players:** Exact one-seat posterior planning now wins 32.305% on independent held-out cohorts. The fully informed final-two-round ceiling with the original first four rounds frozen was 48.15% on those same 20,000 deals. The roughly 15.845-point remaining conditional endgame gap makes a multi-seat common-belief plan especially promising.
- **Six players:** The 14.395% exact one-seat champion is still far below the previously measured omniscient final-two-round diagnostic. Focus on common-belief team coordination, partial policies, and scalable factorization rather than endless single-agent posterior refinements.
- **Combinatorial scalability:** With *public history only*, the unconstrained final remaining-hand assignments have up to 180 physically distinct allocations for 4 players (2,2,1,1), 113,400 for 5 (2,2,2,2,2), and 7,484,400 for 6 (2,2,2,2,2,2), before filtering by prior choices. Transfer the mathematical idea using pruning and dynamic programming, not brute-force copies of four-player code.
- **New hypothesis requiring falsification:** Local coordinate optimality of a Bayesian team plan need not imply joint optimality. Explore coordinated pairwise contingency flips, exact small-state search, and counterexample states. Always validate new candidates against frozen predecessors on disjoint paired deals and report computational cost.


## Session 17 handoff: new five-player three-seat standard baseline (2026-12-03)

The current independently verified **five-player STANDARD research champion** is ThirdFive(five_champion()) in [third_five.py](third_five.py). Its first four rounds and the existing two-seat common-public fifth-round team plan are fixed exactly as before; a third predesignated seat takes an exact posterior best response to that plan. It won 7,167/20,000 = **35.835%** against the old pair's 6,879/20,000 = 34.395% **on the same two new untouched cohorts** (68000000 and 69000000, 10,000 each), paired +1.440 percentage points (95% +1.186 to +1.694). Do not compare this rate by direct subtraction against the old 34.880% on different deals. The math guarantees conditional expectation noninferiority, NOT dealwise dominance: 194 previous winners regressed. [Two completed independent confirmation jobs](https://github.com/udeudeude/solving-count-to-10/actions/runs/47076367245), [passing corrected verification](https://github.com/udeudeude/solving-count-to-10/actions/runs/47076474244). No hidden opponent hands are accessed.

Next priority in five-player games: a fourth-seat exact response to the fixed three-seat strategy, or a joint plan with coordinate/pairwise updates, testing computational cost and independent paired cohorts. For SIX players, do not keep trying tiny clock-phase permutations merely because they are convenient: [phase_clock_screen.py](phase_clock_screen.py) tested 136 target/round/stall-phase candidate conventions per count and found no exploratory simple-core improvements in four/five/six beyond the already established simple four-player reverse clock. Focus six-player computational effort on multi-seat decentralized belief protocols. Preserve a substantial four-player opening-design effort, where reverse_four("all") remains champion. The seven-day pilot must be judged by independently validated discoveries and falsifications, NOT automation compliance or raw GitHub workflow volume.


## Session 19 handoff: private-majority transfer is not the six-player bottleneck (2026-12-03)

A counterintuitive, non-certified two-copy current-target override, tested from the second round onward, won 2,441/20,000 versus 2,409/20,000 for the simple SIX-player rotating-certificate core: **+0.160 +/-0.124 percentage points** (approximate paired 95% interval +0.036 to +0.284). It was supported on two independent 10,000-deal cohorts, and independently reproduced with the canonical engine in [the passing workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/47096950932). FIVE-player transfer was inconclusive: 6,133 versus 6,122/20,000, +0.055 +/-0.410 points. The six baseline here was approximately 12.045%, not the **14.395%** exact-posterior champion. The FIVE champion remains **35.835%**, the FOUR late-plurality champion unchanged. Detailed statistics, negative controls, regression seeds and hand histories: [research log](RESEARCH_LOG.md), session 19; reproducible code: [plurality_transfer.py](plurality_transfer.py).

This negative transfer establishes that superficially attractive private majority tweaks are unlikely to close the much larger six-player coordination gap. Next run should prioritize a shared-public sampled contingent **multi-seat** plan for SIX or a fourth valid posterior best response for FIVE. For any earlier-round perturbation, update the exact model's prior-action likelihoods rather than applying the former posterior unchanged. Treat handplayable simple variants separately from computational champions. Reserve some time for an unusual hypothesis about **deliberately encoding private facts in compulsory public obsolete-card plays**, with a precommitted signaling protocol and a direct win-rate comparison. Continue using one-card-only audit and genuinely untouched paired validation, not champion point estimates on different seeds. Seven-day pilot success remains an evidence question, not a schedule or commit-count question.


## Session 20 handoff: irregular six-player ownership codebook (2026-12-03)

**Real discovery, but compare with the right baseline.** An evolved 5x10 public owner table in [evolved_codebook.py](evolved_codebook.py), with the original sound private 3-copy certificates retained, beat the simple six-player forward-rotation policy **2,687 vs 2,334 / 20,000** on two untouched 10,000-deal paired cohorts (81500000 and 81600000). Paired **+1.765 percentage points**, approximate 95% interval +1.151 to +2.379, and 1,788 regressions. Four separate C++/Python outcome summaries agreed; the canonical game engine plus one-card audits verified both frozen cohorts in [run 47097889484](https://github.com/udeudeude/solving-count-to-10/actions/runs/47097889484). This is the first credible larger-six-player-gain from **true non-clock asymmetric assignment search**, not merely sweeping round/stall phases. The fixed codebook is ten values by five rounds, with multiple value assignments allowed to the same seat.

The incumbent research champion remains six-player `ExactExpectationDecision(bayesian_endgame.champion(), "target")` at 14.395% on earlier seeds. **Do not** infer a direct loss or win by comparing that historical number with the codebook's 13.435% on other cohorts. Our first 100 exploratory paired deals suggested combining the new book with a recomputed exact posterior might help; tiny sample cannot settle this. The next two genuinely untouched **10,000-deal direct head-to-head cohorts** are 81800000 and 81900000, run via [compare_codebook_exact.py](compare_codebook_exact.py) and [the dedicated workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/47098007321). Once verified, choose the six-player champion by *paired* evidence against the old exact champion, report intervals and actual regression witnesses, and update README/research log. In computational posterior comparisons, conditioning on earlier decisions under `BookSix` (not the former base) is compulsory. If the new codebook fails to beat the exact computational champion, preserve its substantial simple-play gain but prioritize opening + shared multi-seat posterior team plans.

Next investigations: compress the 50-entry evolved book into a human-playable convention without destroying its gain; study why asymmetric responsibility in *round one* is valuable; measure whether similarly nonclock ownership and multiple posterior teammates improve FIVE. Every fourth productive session continue genuinely unorthodox ideas, including intentionally using obsolete-card plays as a pre-agreed public code. Maintain the one-card legal boundary and independent seed discipline. The seven-day pilot now contains a genuine new family and meaningful controlled validation, but causal value of hourly scheduling remains unproved.
