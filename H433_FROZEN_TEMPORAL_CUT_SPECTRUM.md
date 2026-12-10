# H433 frozen temporal-cut spectrum: primary FOUR/FIVE/SIX standard

December 10, 2026. Predeclared before reading the new original-deal outcomes. Source: h433_temporal_cut_spectrum_standard.py; independent tests: test_h433_temporal_cut_spectrum_standard.py. The analysis of the final two rounds is **omniscient hindsight**, not legal instructions to players.

## Exact temporal-cut theorem (FIVE and SIX)

After the champion has played respectively four or three full rounds, every seat has **exactly two** cards remaining. Fix unfinished target t and any putative simultaneous penultimate cards A, with the complementary forced last row B. The game can win in those two rows **if and only if** there exists an integer cut c from t-1 through 10 such that every rank t..c occurs exactly once in A, and every rank c+1..10 occurs exactly once in B. Necessity: let c be the highest rank actually counted after A. Sufficiency: the prescribed singleton prefix counts in A, and all subsequent needed ranks occur once in B; if A counts beyond c, the residual suffix is only shorter. This is an exact logical condition, not probabilistic.

**Special case: precisely one surviving copy of every required rank.** Each seat holding two distinct required ranks a<b imposes a<=c<b. Seats holding zero or one needed rank impose no restriction because an obsolete filler is available. Thus all winning cuts are precisely the intersection of these integer intervals with [t-1,10]. Empty intersection proves the game is physically lost despite every required rank surviving. One publicly observable target and locally known cards are not enough to evaluate this intersection: it requires others' hands, so the checker is forensic.

**Original-deck legal and reachable counterexample, BOTH FIVE and SIX:** after legally reaching public target7, leave two private pairs (7,8) and (9,10) and distribute only obsolete cards across the other seats. There is no possible cut because [7,7] and [9,9] are disjoint. Change the pairs to (7,9) and (8,10) without changing the original rank multiset or the publicly played rows: then cut8 is feasible and first row 7+8, second row 9+10 wins. Tests reconstruct entire thirty-card private deals, original publicly attributed 4/3 row prefixes, and independently enumerate all 32/64 choices.

FOUR differs: 8/8/7/7 leaves 3/3/2/2 at its penultimate sixth row and still 2/2/1/1 for the seventh. Exhaustively enumerate BOTH sixth and legal seventh action choices, never an illegal eighth turn. We do not pretend the two-card cut-interval theorem applies to FOUR's geometry.

## Frozen empirical falsifier

On six independent ORIGINAL thirty-card 300-deal development blocks (two each for FOUR/FIVE/SIX), compute the full physical cut spectrum after the unchanged qualified champion opening. Record its **number of distinct winning first-row stop cuts**, number of actual winning action schedules, possible-win ceiling, and the incidence of one-copy required ranks and disjoint intervals. Independently replay all 1,800 champion histories through the original physical simulator. Preserve 1,800 seed-aligned champion/oracle/cut flags and signed-free two-byte cut masks in stdout for archival comparison, plus counterexample seeds.

FIVE/SIX single-rank interval classification is checked against exhaustive two-row game replay in *every eligible source position*. Two independent 300 cohorts per count: FOUR seeds 20406340000 and 20406341000; FIVE 20406350000 and 20406351000; SIX 20406360000 and 20406361000. No championship holdouts, and no THREE optimization.

**Hypothesis, deliberately falsifiable:** most omnisciently recoverable losing FIVE/SIX states have *one* feasible temporal cut, an information bottleneck for distributed response charts. If multiple cuts dominate, reject the special emphasis on cut prediction. Distinguish the exact theorem from occurrence rates and the live champion victory rate. No new actual playable strategy is being promoted by this diagnostic.

## Research decision

Use spectrum concentration to design future own-hand/public-history **preagreed cut charts**, not live consultation of other private hands. Large paired-seed actual policy comparisons and distinct independent confirmation holdouts remain mandatory before upgrading FOUR H384 / FIVE H398 / SIX H196. Score the seven-day pilot by genuine wins and new proofs, not workflow activity.
