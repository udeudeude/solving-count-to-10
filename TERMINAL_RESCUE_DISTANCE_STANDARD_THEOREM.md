# Terminal rescue distance and public anti-information nominations

Scope: FIVE and SIX **STANDARD**, 30 cards with three copies of each 1..10;
one card per active player per simultaneous round. The early public transcript
consists of four rounds (FIVE) or three rounds (SIX); exactly two cards remain
per seat. Players may not discuss decisions or reveal hands after dealing.

## Theorem 1: exact frozen-prefix rescue distance

Fix a complete legally attributable public prefix and a *physical* residual
state \\(H_0,\\ldots,H_{n-1}\\), each residual hand containing two card
copies. Let \\(a_p\\) be the card value each player actually selected in the
penultimate round under a frozen legal protocol.

Enumerate every \\(b\\in\\{0,1\\}^n\\). For each vector, choose the
indexed card \\(H_p[b_p]\\) for the penultimate round and the other indexed
card \\(H_p[1-b_p]\\) for the final round. Apply the original singleton-only
increment rule to both simultaneous sets of cards. Define \\(W\\) as the set
of vectors that achieve ten.

If \\(W\\) is empty, this particular prefix has no winning continuation,
even with a full-information coordinator. Otherwise define

\\[
d^*=\\min_{b\\in W}\\sum_{p=0}^{n-1}
\\mathbf1\\{H_p[b_p]\\ne a_p\\}.
\\]

The minimum **exactly** equals the fewest players who must change their
penultimate publicly revealed **card values** to convert the reference
continuation into victory without altering earlier rounds.

**Proof:** The player has only two cards, so every legal two-round
continuation is completely determined by a binary choice in the first round;
the final card is forced. The exhaustive set \\(W\\) contains every winning
continuation by construction. The summand counts precisely those seats whose
played value changes; physically distinct duplicate copies are not different
actions. Minimization proves both achievability under full information and the
impossibility of winning with fewer changed seats. QED.

**Corollary:** A failed, salvageable endgame with \\(d^*\\ge2\\) cannot be
saved by *any* one-seat override against the original, fixed teammates, even
if that player is omniscient. At \\(d^*=1\\), such a one-seat rescue exists
physically; it does not follow that a player with only their private hand and
public information can identify the winning change.

This is a **diagnostic**, never a legal player oracle. The outside scorer reads
all hands; actual policies do not. The min-distance histogram partitions
recoverable late failures by minimal coordination order, but is not a global
bound on protocols that alter their opening plays. Audited against a second
literal two-round enumerator and the original full-game engine.

## Theorem 2: public seat nomination preserves the posterior

Suppose the first three SIX rounds are fixed by prearranged reference policy
\\(\\pi\\), and there are two publicly determinable spare seats after that
prefix. Let the team choose one spare by any deterministic function
\\(f(h)\\) of **only** the publicly attributed three-round history. The chosen
spare locally selects the better of its two cards under an exact posterior
conditioned on \\(\\pi\\), its own two cards, and \\(h\\). Everyone else
plays the reference fourth-round action.

Because \\(f\\) cannot change before the prefix exists, all opening
likelihoods remain those of \\(\\pi\\). Conditional on the public history
and nominated player's private pair, the exact scorer can compare two
choices against unchanged teammates and select the higher conditional
probability of victory. Thus the modified policy has **nonnegative expected
win improvement versus the same fixed reference** across the original
deal distribution. This is neither pointwise no-regression nor a claim that
one public nomination dominates another.

The source implementation is [dynamic_spare_six.py](dynamic_spare_six.py).
The specialist is the established [ConditionedSpareSix](conditioned_spare_six.py);
no modified-opening Bayesian model is silently reused.

## Novel hypotheses and falsification controls

- **H82: anti-information allocation.** A spare that publicly participated in
  more duplicate-valued collisions may have preserved more later-critical
  resources, and allocating the exact best-response calculation to it may
  outperform allocating it to the other spare. The inverse collision-minimum
  nomination is a prespecified counter-hypothesis. These are empirical,
  not theorems.
- **H83: public-target gating.** The optimal spare seat might depend on the
  frontier after three rounds. Prespecified parity, target>=5 and target>=7
  gates test this without a private-hand side channel.
- **H84: the endgame deficit is partly multi-seat rather than single-seat.**
  The exact rescue-distance atlas tests how frequently otherwise winnable
  losses need two or more simultaneously changed seats. The result determines
  whether another isolated Bayesian specialist is strategically promising.
- **Exact redundancy control:** Every SIX seat plays exactly one card in each
  of the three opening rounds. Every such play is either singleton-valued or
  colliding. Therefore \\(singleton_p=3-collision_p\\), so public
  `singleton_max` and `collision_min` select exactly the same role, with
  the same high-seat tie-break. Matching outcomes test the instrument; the
  identical results must not be presented as independent evidence.

## Methodological constraints

The development seeds for public specialist nomination are 496600000..
496600449 and 497600000..497600449. The exact late rescue atlas uses four
disjoint cohorts: FIVE 498500000..498501499 and 499500000..499501499;
SIX 498600000..498600699 and 499600000..499600699. These are **not**
promotion holdouts. Before evaluating candidates, freeze new untouched seed
ranges and the single preselected challenger. Preserve first rescue/regression
seeds and paired confidence intervals. The full-information oracle never
supplies choices to a gameplay policy.

All descriptions distinguish **proof** (exhaustive fixed-prefix binary
representation and conditional best-response expectation), **hypothesis**
(publicly observed prior collisions predict valuable residual), and
**empirical observation** (to be reported only after completed jobs).
