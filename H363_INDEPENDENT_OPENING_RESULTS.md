# H363 independently reconstructed original SIX first-row factorial

**9 December 2026; independent LOCAL execution completed, repository
source verification separately submitted.** This exercise uses a standalone,
from-scratch Python implementation that imports no prior policy or planner.
[Reproducible independent source](h363_independent_first_row_audit.py) ·
[dedicated repository verification workflow](.github/workflows/h363-independent-first-row-audit.yml).
It examines **first row only**. Do NOT report any values below as completed
game-win probabilities or as evidence that a SIX champion improved.

## Exact marginal over all original five-card private hands

For a fixed six-player seat, a private rank multiset containing counts
\(n_v\) has physical weight
\(\prod_{v=1}^{10}\binom{3}{n_v}\) out of
\(\binom{30}{5}=142,506\) possible five-card physical hands.
An exhaustive independent enumeration of every allowable private
multiset establishes expected numbers of CHANGED seat decisions per
original SIX first row (physical numerator / 142,506):

| Comparison of first-row factors | Exact numerator | Mean changed seats / original game |
|---|---:|---:|
| unprotected OLD → unprotected NEW cycle (00→01) | 254,616 | 1.786704 |
| unprotected OLD → protected OLD (00→10) | 75,393 | 0.529051 |
| protected OLD → protected NEW cycle (10→11) | 145,875 | 1.023641 |
| unprotected NEW → protected NEW (01→11) | 112,593 | 0.790093 |
| unprotected OLD → protected NEW (00→11) | 221,268 | 1.552693 |

The last value independently reproduces H362's previous census. For
comparison, the exact expected numbers of rank-five **played seats**
per game are 74,628/142,506 = **0.523683** in mode00,
64,914/142,506 = **0.455518** in mode01, and
79,641/142,506 = **0.558861** in BOTH protected modes10 and11.

**Unexpected:** protecting rank5 does **not** mean playing rank5 less.
It *increases* its expected first-round expenditure relative to both
unprotected cycles because the charter actively prioritizes certified
rank-five holders, while ruling out disastrous three-player duplication
of the same physical rank. Safety is about DISTRIBUTION of expenditure,
not simply its average.

## Further new pointwise theorem

For EVERY original five-card private hand in every SIX seat, all FOUR
factorial policies make the same rank1..4 decision (or all choose >4).
More strongly, the TWO protected modes 10 and11 make the same decision
among ranks1..5 (or both choose >5). Thus **protect-old and protect-new
count through rank5 on exactly the same set of original 30-card physical
deals**. No sampling is needed for that equivalence: both first select
the smallest authorized rank up to5 before applying different fallback
cycles to cards6..10.

This makes the forthcoming full-game 10-versus11 comparison especially
discriminating: any difference in legal game wins CANNOT be attributed
to immediate counting through rank5. Changes among high cards
could still affect later resources and public inference.

## Two fully independent original-deal physical-shuffle samples

Two disjoint consecutive-seed cohorts, 10,000 each, starts
**18181000000** and **18182000000** (not any H363 full-game test
seed). All 30 physical cards were shuffled before dealt
5 to each of six seats. The independent auditor verified the above
pointwise equalities on every sample and zero rank5 triples under
protected modes.

| Opening outcome, 20,000 original deals | 00 unprotected OLD | 01 unprotected NEW | 10 protected OLD | 11 protected NEW |
|---|---:|---:|---:|---:|
| Counted through rank4 | 2,290 | 2,290 | 2,290 | 2,290 |
| Counted through rank5 | **714** | 568 | **933** | **933** |
| Three rank5 cards played at once | 22 | 24 | **0** | **0** |
| Total rank5 cards played | 10,380 | 8,907 | 11,051 | 11,051 |
| Some rank5..10 tripled | 110 | 195 | 146 | 155 |

Pooled matched ORIGINAL physical deal differences in through-rank5
probability: 00→10 protected on old cycle,
**+219/20k = +1.095 percentage points** (469 rescues /250
regressions, two-sided exact paired p = 2.54e-16,
approximately 95% +0.833 to +1.357 points).
01→11 protected on new cycle,
**+365/20k = +1.825 points** (712/347, p = 1.32e-29,
approximately +1.507 to +2.143 points).
00→01 changing only the cycle, unprotected,
**−146/20k = −0.730 points** (388/534, p = 1.71e-6).
When protected, the cycle changes immediate rank1..5 counting
**zero times across all original deals, proven exactly**.

The two 10k cohorts independently agree in direction for
the protection effects, but these are still FIRST-ROW conditional
signals. Deliberately do not extrapolate them to whole-game wins.
Completed-game outcomes from the genuinely separately reconditioned
[frozen H363 factorial](H363_FROZEN_FACTORIAL_FIFTH_RANK_SIX.md)
are needed to determine whether spending rank5 differently helps
or harms six-player team victory.

## Research verdict

Exact proof plus 20k original-deal observation: rank-five protection
regularizes expenditure and increases immediate chain progress,
while the high-rank cycle has no effect on that progress once the
rank-five guard is active. This is a strong mechanistic separation
for H363, **not a new complete-game champion**. FOUR and FIVE
remain separate primary variants that need their own chart designs;
this note does not prescribe six-player roles for those counts.
