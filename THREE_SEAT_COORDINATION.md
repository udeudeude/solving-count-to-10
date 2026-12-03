# Exact three-seat common-public coordination (six-player STANDARD)

## Legal strategy and optimization target

This is the **one-card-per-active-player** six-player variant. There are
three copies each of cards 1 through 10; after three compulsory rounds all six
players hold two cards. A publicly pre-agreed algorithm conditions on the
first three rounds' attributable reveals produced by the frozen `BookSix`
opening. Each player sees only their own pair and those public reveals.
There is **no communication or revelation of private hands after dealing**.

For a fixed public transcript \(H\), let \(W(H)\) be the feasible complete
assignments of the twelve unplayed physical card copies, consistent with
all six players' observed `BookSix` choices on the three earlier rounds.
Each complete assignment carries the integer number \(m(w)\) of
distinguishable physical-copy allocations it represents.

Nominate the same two fourth-round seats previously used by `JointSix`,
and their publicly fixed successor as a third seat. For each seat \(s\),
a **prescription** \(a_s(h_s)\) specifies which card it plays if its hypothetical
private pair is \(h_s\). The algorithm for reconstructing each prescription is agreed before
dealing; after the first three rounds, everyone can compute the same
contingency tables from public information. Players privately execute
*only their own* pair's entry.
Non-nominated players continue using `BookSix`; fifth-round cards are forced.

Define the complete-world payoff tensor (8 actions for three seats):

\[
P_H(h_0,h_1,h_2;i,j,k)=
\sum_{\substack{w\in W(H)\\w_s=h_s}}
m(w)\,\mathbf{1}\{\text{the resulting round-four and round-five plays win}\}.
\]

The conditional expected win probability of prescriptions \(a\) equals

\[
V_H(a)=
\frac{\sum_{h_0,h_1,h_2}
 P_H(h_0,h_1,h_2;a_0(h_0),a_1(h_1),a_2(h_2))}
 {\sum_{w\in W(H)}m(w)}.
\]

The numerator and normalizer are exact **integers**. This is not sampling
imaginary opponents for the player's decision, nor is it an omniscient
playing policy: the same contingent maps are available to every player
and the actual opponent hands are never arguments to these maps.

## Conditional noninferiority theorem

The initialization is (1) the established two-seat `JointSix` public
contingency maps, with the third seat still following `BookSix`;
(2) an exact best response for **each hypothetical third-seat pair**;
(3) repeated exact best responses for each of the three seats, stopping
when no individual private-type prescription has a strict improvement or
after a predeclared bounded number of passes. All ties retain the incumbent.

Let \(V_J\), \(V_T\), \(V_3\) be the exact conditional expected success
after (1), (2), and (3). Then, for every reachable public history,

\[
V_3(H)\ \geq\ V_T(H)\ \geq\ V_J(H).
\]

The first inequality follows because each coordinate update either keeps
the old card or chooses a strict conditional team-payoff improvement.
The second follows from exact maximization over each third-seat private
pair. In stage (2), the policy is **exactly the ThirdSix prescription**, not
an independently acting specialist incorrectly forecasting others.

Integrating these pointwise conditional inequalities over the same
unchanged first-three-round history distribution gives unconditional
noninferiority of the new `JointThreeSix` policy versus `ThirdSix`.
The theorem assumes the stated 30-card physical prior, fixed opening,
and correctly computed public posterior. It does **not** establish
pointwise dominance for individual deals, globally optimal prescriptions,
or protection against simultaneous multi-type coordination traps.

## Independent checks and preliminary observations

- `joint_three_six.py`: complete physically weighted enumeration, 8-entry
  action payoff tensor, monotone coordinate optimization, normalization and
  incumbent score parity against separately implemented `joint_six.py`.
- `test_joint_three_six.py`: normalizer agreement, exact expected-score
  dominance, one-card legal replay, publicly attributable past moves,
  forced duplicate-only types, and **independent** third-seat value parity
  against `third_six.third_scores` (a different dynamic-programming
  posterior conditioned on the player's own pair).
- `joint_three_diagnostics.py`: a Rao–Blackwellized estimate of the
  conditional expectation gain, which is less noisy than just comparing
  realized zero-one victory outcomes.

**Frozen development 150 hands:** seeds `89800000..89800149`, both
`ThirdSix` and `JointThreeSix` won **26/150**, with one rescue and
one regression (sampled paired difference zero, normal 95% half-width
1.854 percentage points). The exact, history-conditioned estimator gave
**+0.145756 ± 0.085704 percentage points** (95% half-width), with
strictly positive improvement in **21/150** sampled public histories.
The greatest single-history conditional improvement was **4.460479
percentage points**, not the mean improvement. This exact conditional
calculation is not an independent held-out performance validation. Since
there exists a positive-probability reachable history with a strictly
positive conditional gain, the theoretical expected improvement over
ThirdSix is **strictly positive**, not merely nonnegative, under the model.
A complete-deck witness at seed 89800010 has exact gain **408/9147**
conditional probability units; seeds 89800029 and 89800106 demonstrate
a rescued win and a regressed win, respectively.

The additional private-type parity test initially failed because it
incorrectly called a *two-distinct-choice* scorer for forced
duplicate-only hands. The test was corrected to sum the exact positive
best-response increments only for flexible types; the subsequent
[passing skeptical workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/47150635069)
verified the identity. The correction changed no strategy or score
calculation.

**Predeclared independent paired holdouts:** seeds `89900000..89909999`
and `90000000..90009999`, 10,000 per separately executed cohort. No
candidate change is permitted after inspecting these results. An
estimated expected gain of 0.146 percentage points on the small
development sample does **not** guarantee a statistically decisive
20,000-deal binary comparison. Keep the **18.450% ThirdSix** as the
published incumbent unless genuinely independent evidence justifies
promotion.

## Unorthodox hypothesis U27-2

*Coordination improvements may be reliably measurable in expected team
payoff even when realized head-to-head game outcomes look tied or worse.*
The complete public state can be used as a Rao–Blackwell control variate:
under a correct model, for every observed \(H\), the conditional expected
performance increment is exact. Unlike more simulation brute force,
this reduces outcome variance without observing opposing private cards.
Test whether the exact posterior mean predicts an independently held-out
binary outcome when both are measured on the same frozen cohort.
This is a diagnostic of the model and of premature champion claims.

See [RESEARCH_LOG.md](RESEARCH_LOG.md) for full historical controls,
hypotheses, negative results, and holdout handoff.
