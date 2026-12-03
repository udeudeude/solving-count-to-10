# A common-public Bayesian improvement theorem for Count to 10

Status: **mathematical theorem** under explicitly stated assumptions, not a
claim that the full game is solved or any protocol guarantees victory.

## The legal decision problem

Consider one fixed late-game round, just after a publicly attributable history
`h`. The players cannot talk after dealing and may not reveal their hands.
Before dealing, however, everyone may agree on a deterministic algorithm.

Let `t_i` denote player `i`'s *private remaining-card multiset*.
A common publicly reconstructible posterior `P(t_1,...,t_n | h)`
assigns probability to complete remaining-hand allocations consistent with:

1. the known original deck (three physical copies of each value 1 through 10);
2. the first rounds' deterministic public policies and attributable plays;
3. each player's original hand size and the mandatory one-card simultaneous
   plays (including unequal hand sizes, when present).

The posterior is **over hypothetical worlds**. Nobody learns which world is
real. Five-player hands have two cards each after four rounds, and six-player
hands have two each after three. Four players instead begin with unequal hand
sizes (8, 8, 7, 7); after six rounds their final-two-round holdings are
(2, 2, 1, 1). A correct four-player posterior must retain that asymmetry.

For each private type `t_i`, `A_i(t_i)` is the set of legal currently
playable card values. A publicly specified *contingency table* `f_i(t_i,h)`
chooses one of them. Once these local tables are fixed, the probability of
team victory can be evaluated exactly by summing physical-card-weighted
possible worlds and applying the collision/count-forward rules.

## Theorem: a correctly modeled private best response cannot hurt in expectation

Fix a public history `h` and **all other players' actual complete contingent
strategies** `f_{-i}`. For every possible local private type `t_i`, define

`S_i(t_i,a) = sum_(t_-i) P(t_i,t_-i | h)
                 * Win(t_i,t_-i,a,f_-i(t_-i,h))`.

Here `Win` is 1 exactly if the prescribed simultaneous play followed by the
mandatory remaining round wins, and 0 otherwise. The terms are unnormalized;
normalizing a particular local type never changes its best response.

Choose `f'_i(t_i,h)` maximizing `S_i(t_i,a)` over legal actions, retaining
the former move when the best scores tie. Then, with all other policies fixed,

`P(win | h, f'_i, f_-i) >= P(win | h, f_i, f_-i)`.

**Proof.** Group the conditional expected team win rate by the updated
player's private type:

`P(win | h, f) = sum_(t_i) S_i(t_i, f_i(t_i,h))`.

For every local type the replacement action weakly increases its summand,
because the former action remains among the alternatives. Summing the
nonnegative differences gives the claimed inequality. QED.

The same holds after conditioning on any *actual individual private type*
`t_i` compatible with `h`, with the expectation only over still-hidden
other players' cards. Thus no after-deal communication is needed to implement
the improved local mapping. Every player can compute the identical public
algorithm and privately consult the appropriate entry.

## Corollary: properly ordered common-public coordinate ascent

Repeatedly update one player's **entire** private-type contingent table while
holding *the other players' current, correctly modeled tables fixed*.
Each strict update increases exact conditional team win mass. There are
finitely many deterministic contingent tables, so coordinate ascent with
strict-only changes eventually stops. The last strategy is at least as good
as the starting strategy **in conditional expectation for each public history**.

This does **not** establish a global optimum. Two or more players could have
to change simultaneously to escape a coordinate-wise local optimum. Nor
does the theorem establish strict improvement on every deal or strict
improvement in a finite empirical confirmation sample.

## Implementations and limitations

- `joint_five.py` and `joint_six.py` perform the public contingency
  updates for two coordinated players, with physical-card multiplicities.
- `third_five.py` and `third_six.py` add one properly conditioned
  *private* best response after the two existing coordinated players.
- `fourth_five.py` models the previously added third teammate's
  **actual** pair-dependent choice before optimizing a fourth seat.
  This matters: substituting the old baseline's move for a teammate who has
  already been changed generally **invalidates the theorem**.
- `multi_exact_six.py` deliberately allows simultaneous independent
  specialists to optimize against the **wrong** old teammate model.
  Its all-six control demonstrably loses games, illustrating why better
  individual forecasting is not automatically better teamwork.

The conditional theorem is **ex ante**, not pointwise. For instance,
six-player seed `85900029` wins with one expert but loses with the later
two-seat coordinated policy, although its exact posterior *expected*
win mass increases. Randomized or imperfectly computed posteriors demand
separate analysis. All numerical championship claims require independent
paired-seed confirmation, explicit uncertainty, counterexamples, and legal
information audits.

## Connection to established decentralized-team theory

The *general* common-information theorem above is not an original
discovery of this project. The conceptual formulation is the
**common-information coordinator** of Nayyar, Mahajan, and Teneketzis,
[Decentralized Stochastic Control with Partial History Sharing: A Common
Information Approach (2013)](https://doi.org/10.1109/TAC.2013.2239000):
the coordinator uses universally known history to issue *prescriptions*
mapping each player's still-private information to action. Count to 10
requires no physical coordinator, because the same deterministic algorithm
can be executed independently by each player before choosing a card.

The alternating improvement method is closely related to
**joint-equilibrium search for policies (JESP)** and
*person-by-person optimality*, described by Oliehoek and Amato in
[A Concise Introduction to Decentralized POMDPs (2016)](https://www.ccs.neu.edu/home/camato/publications/OliehoekAmato16book.pdf).
That literature warns that an alternating-best-response fixed point can be
an arbitrarily poor joint solution and motivates **random restarts**,
not just further single-seat adjustments.

The project-specific contribution is the exact, physically weighted
posterior under publicly attributable one-card compulsory plays, its
legal private-hand execution, and independently confirmed numerical
gains in the 4/5/6-player game variants. The next question is whether
**searching over whole public prescriptions jointly** recovers victories
that sequential best responses cannot, especially for six players.

## Research directions

1. Solve the common-public three- or four-player contingency problem using
   block-coordinate or pairwise updates rather than one-seat updates.
2. Compare achievable conditional gains against the fully informed
   final-two-round feasibility oracle. That oracle is diagnostic, not
   attainable by these legal policies merely because the hands are winnable.
3. Seek compressed human-executable versions of the computer-assisted
   contingency tables, then test whether compression preserves actual wins.
4. Test the unorthodox hypothesis that a deliberate *temporary reduction*
   in conditional expected wins at one coordinate can permit a much larger
   joint improvement after two or more other coordinates change. This is a
   departure from monotone coordinate ascent and requires independent
   out-of-sample evaluation; the theorem does not endorse it.
