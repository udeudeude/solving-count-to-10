# H131: Safe-subset synthesis for FOUR, a miniature formal methods problem

## From vetoing the entire team plan to selecting provably safe partial plans

H129 independently confirmed a true original-deal expected-value
improvement for FOUR but also lost 10 older H110-winning games.
H130's **public all-or-nothing veto** prevented regressions in an
independent exhaustive support proof, but its first two paired n400
development blocks retained only one additional physical victory.
In cohort A it vetoed an otherwise winning H128 improvement.

H131 applies the formal methods idea of **shield synthesis**.
At each legal public six-round FOUR prefix, derive H128's *hand-type*
contingent plan (seats 0/1) and its frozen H110 starting plan. Collect
the finite set of distinct local hand-type prescriptions where H128
suggests a changed rank. Let `F` be these changes.

If the complete H128 team plan is already **publicly certified
pointwise safe** by H130, retain it unchanged. Otherwise enumerate
all `2^|F|` subsets up to a prespecified 12-flip complexity cap.

Each subset defines a deterministic PUBLIC pair of private hand-type
prescriptions: altered H128 action for precisely those hand types in
the subset, unchanged H110 elsewhere. Evaluate each hypothetical
jointly compatible ORIGINAL physical 8/8/7/7 deal that reproduces
the public opening. Reject any subset for which that deal wins under
H110 but loses under the subset. Among remaining subsets, maximize
true original-deal weighted team winning mass, resolving ties in favor
of the existing baseline table.

**Theorem 1: Every H131 program is pointwise no-regression relative
to frozen H110** (provided public original-world support and terminal
oracle are exhaustive and sound). This follows because the
actual physical deal is a member of the publicly generated support.
When the flip complexity cap is exceeded, simply retain H110, which
is feasible by definition.

**Theorem 2: Conditional true expected success of H131 is at least
as high as H130, at every reachable common public prefix**.
When H130 accepts H128, H131 uses the same H128 plan. When H130
vetoes, H131's feasible subset family contains the zero-flip H110
plan, exactly matching H130. Thus maximizing weighted success
weakly dominates that fallback. It may still be less successful
in expectation than unrestricted H128, which is not pointwise safe.

These are formal comparisons of the same prior and reference,
not guarantees that H131 wins more individual games than H130.
An admissible plan can rescue one game and lose an H130 rescue
while still preserving H110 successes. The true-original likelihood
enters **only** the objective, not the hard no-regression constraints.
Both seats compute identical public plan independently and look up
only their own two-card hand, with no after-deal communication.

## Falsification and development

Independent test `test_h131_safe_subteam_four.py` reconstructs
multiple H130 public-veto prefixes, checks exact safe-subset score
monotonicity and independently replays original physical game outcomes.
`test_h130_public_safety_four.py` independently verified the public
support enumerator's exact hypothetical terminal outcomes against
unmodified `game.play` for complete physical rank worlds.

New paired FOUR one-card DEVELOPMENT seed blocks, each n400:
**837400000** and **838400000**. Compare frozen H110, independently
promoted H128, pointwise-safe H130 and new pointwise-safe H131.
Preserve exact rescue/regression witnesses and count previously
vetoed public prefixes recovered by partial subset optimization.

No claim of empirical gain until both jobs pass. No promotion from
development without an untouched independent holdout. If no partial
safe gain appears, this is a valuable negative result about the
restrictiveness of the game's physical information constraints.

## Wild hypotheses ledger

- H131A A formally verified safe controller can obtain improved
  success WITHOUT perfect probabilistic modeling, because uncertainty
  affects optimization but not the preservation constraint.
- H131B Nonlocal interference between two players' private action
  prescriptions means dropping *one* flip may restore safety while
  retaining other useful coordinated changes.
- H131C A public prefix can be interpreted as a finite safety game
  against an adversary choosing the hidden physical deal. The
  mathematically correct optimization object is a safe **policy
  table**, not a single nominal move.
- H131D Small exact residual worlds for FOUR may make this feasible
  where it remains computationally unrealistic for equal-hand SIX.

Current confirmed champions: FOUR H129, FIVE H127, SIX H126.
Seven-day pilot eight independently confirmed incremental gains.
