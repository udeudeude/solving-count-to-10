# Recurring Research Protocol (pilot v1)

Purpose: produce cumulative, independently verifiable advances toward solving Hunter's Count to 10. This protocol is experimental; revise it when evidence shows a better way.

## Research target: standard four-, five-, and six-player games (priority update, 2026-12-02)

The user prioritizes the **one-card-per-active-player variants with 4, 5, and 6 players**. Spend approximately 85-90% of research effort on these counts. Work on the special three-player two-card game only as a source of transferable concepts, not as the main optimization target. Keep separate champion policies, paired benchmarks, uncertainty estimates, and loss counterexamples for each player count.

The first independently sampled reference performances (10,000 deals per count, seeds 32000000-32009999) are 62.27% for 4, 29.68% for 5, and 11.80% for 6. Future challengers must beat these on **untouched** deal cohorts, not by tuning to this public benchmark. Respect the predeclared distinction between exploratory training, selection, independent validation, and skeptical replication.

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
