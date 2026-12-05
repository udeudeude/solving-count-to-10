# H120: Public signaling with a policy-correct SIX posterior

## Frozen exploration and why it matters

The H118 exact public planner yielded +29 net wins on two independent
4,000-deal cohorts versus the **old** protected SIX shield, but its paired
two-sided p=0.0594 did not justify promotion. The H116 zero-support guard
is the current confirmed champion at 20.5333% on its distinct 12,000-deal
holdout. H119's after-the-fact certified veto never activated on 500
development deals. Neither old H118 nor H119 seeds are used to select H120.

**H120 hypothesis (common-information coordination):** A strategically
redundant earlier move can encode private information. That information,
once publicly and attributably revealed at the end of a simultaneous
round, permits all six players to calculate a better identical contingent
last-opening plan. This is an empirical *hypothesis*, not a guaranteed
population improvement.

**One precommitted signaling code**, at SIX's third round (history length
2): only if the confirmed H116 reference also plays an already obsolete
rank and own three-card hand has at least two *distinct* obsolete ranks,
choose the smallest obsolete rank when own hand includes the current
target or its successor, otherwise choose the largest obsolete rank.
All other choices remain H116. This binary alphabet is sometimes
degenerate; observable signal bits must not be claimed in those cases.
All decisions occur without communication during the game.

**Two-stage strategy:** Following the public third-round attributable
reveal, enumerate exactly all compatible private two-card rank worlds
*under the signaling policy*, not H118's old policy. Start a common
table from the now-confirmed H116 policy. Perform exact weighted team
coordinate ascent at the fourth round only for histories with at most
2,000 or 10,000 distinct rank worlds (2 passes, forward order).
Fallback to H116 when the cap is exceeded or the target has exhausted
a necessary rank. The true private pair selects the appropriate
precomputed public table entry. This is a valid distributed protocol:
no live actor reads another player's actual hidden cards.

## Mathematics: scope and proof

1. **Immediate-frontier invariance for a single changed signal.** Both
old and signaled ranks are strictly smaller than the public target.
Holding every other simultaneous rank fixed, the multiplicity of each
rank at or beyond the target is unchanged. Thus the current-round
target advance is identical. When several signals are changed
simultaneously, the same conclusion applies. This says nothing about
future consequences of consuming different cards.

2. **Conditioned physical-world support.** For each rank world,
reconstruct the three earlier actions of every candidate seat from its
hypothetical residual pair plus the publicly played ranks for that seat.
The observed history has strictly positive likelihood if and only if
all reconstructed actions match the new deterministic signaling policy.
With each physical copy labeled and an equiprobable initial deal, the
prior multiplicity of a compatible rank allocation is exactly the
product of successive binomial selection counts; incompatible worlds
have weight zero. On a reachable legal public history, the true
physical allocation is necessarily supported.

3. **Conditional expected-value monotonicity.** Starting from H116's
private-pair action table, each serial coordinate update changes one
pair-to-action prescription only if the exact total weighted winning
mass over the fixed public support strictly improves. Therefore the
final table's conditional expected wins under the *signaled policy's
correct prior opening likelihood* are no fewer than those of H116's
table on that same public history. This does NOT compare H120 to
unchanged-opening H116 overall; earlier signals change physical
resource allocation. Nor does it imply pointwise non-regression.

4. **A necessary caveat about information:** The old public planner is
*not valid* on histories created by signaling merely because it can
still compute tables. Its likelihood may exclude the true hand.
Conditioning correctly on the chosen signaling code is indispensable.

## Unorthodox hypotheses ledger

- **H120A: gratuitous-looking obsolete-card choices constitute a
  communication alphabet**, not merely wasted cards. Test whether
  conditional posterior changes ever pay for consuming a different
  rank, despite no immediate loss of frontier progress.
- **H120B: stronger public disclosure may reduce future victories.**
  An informative choice is also an irreversible expenditure of a
  physical card. The classical nonnegative value of cost-free
  information does not establish that this costly signal is good.
- **H120C: computation caps can invert the expected effect of signaling.**
  A message might sharpen the compatible posterior enough to make exact
  planning feasible, or broaden it and force fallback, depending on
  how rank copies and policy choice interact.

## Preregistered DEVELOPMENT experiment

Two disjoint paired 300-game SIX STANDARD cohorts:

- A: 973600000 through 973600299.
- B: 974600000 through 974600299.

Every policy faces the same physical 30-card deals. Arms:
H116 current champion; H118 old-opening exact planner (cap 10,000);
H120 signal only; H120 signal+exact team (caps 2,000 and 10,000).
The H118 arm is a contemporaneous comparator, **not** a new confirmation
of its already viewed holdout. No outcome-based variant changes are
permitted within the two cohorts. Only if a plausible, test-passing
positive paired result emerges will one candidate be frozen *before*
any untouched validation seeds.

Skeptical prerequisites: all base 4/5/6 engine and champion tests,
original-source replay, identical first two rounds, identical third
round for signal and signal+team, true-world compatibility with the
new public likelihood, and exact weighted monotonicity for all
completed public tables. The audit reports actual third-round
interventions, first rescue and regression witnesses, paired
uncertainty separately for each cohort. If signal never activates,
that is a negative result and should redirect research rather than
be obscured by a positive computational claim.

This cycle devotes all new simulation and design to SIX STANDARD;
FOUR and FIVE frozen champions remain comparison references; the
THREE two-card variant is untouched.
