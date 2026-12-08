# H296: Exact single-claimant/private-monopoly theorem

**Proof; not a claim of improved complete-game wins.** Applies to the original
4/5/6 STANDARD rule at round TWO, where every seat still has at least FOUR
cards and no rank has more than THREE physical copies. Thus every seat holding
a target card can legally choose a non-target discard if it is not authorized.

Let public history determine that exactly `m >= 1` copies of current target
remain, and let `r_i` be the private number held by player i, with
`sum_i r_i = m`. Fix a publicly nominated single player q. Preagree:

1. Any seat holding **all m remaining copies** plays target.
2. Otherwise q plays target iff they hold at least one copy.
3. Every other seat plays some non-target card.

**Exact theorem (any original-deck conditioned probability distribution):**

`Pr(exactly one target is played) = Pr(some player holds all m)
                                  + Pr(0 < r_q < m)`.

**Target-collision probability is exactly zero.**

Proof: If all m copies belong to one seat, that sole monopoly holder plays,
while no other player can play a target. Otherwise nobody has the private
monopoly certificate and only q is allowed to play the target. These events
are disjoint and exhaustive for a unique target play.

If `m=1`, the sole surviving holder knows this and necessarily succeeds in
counting the target on this turn, as long as still active. For `m=2,3`, the
incremental contribution from the nominee is not its raw probability of
holding target; it is the probability of being a **nonmonopoly holder**.
Therefore the optimal collision-free single nominee is

`argmax_q Pr(0 < r_q < m | agreed public information)`.

### Concrete counterintuitive example

With probability 3/5, seat A holds BOTH target copies. With probability 2/5,
seats B and C hold one each.

- A is the most likely target holder (60%), yet nominating A succeeds 60%.
- B is a less likely holder (40%), yet nominating B succeeds **100%**.
- The improvement comes entirely from the monopoly certificate: A already
  self-claims in the 60% case, so nominating A again adds nothing.

This is an exact probability counterexample, not an assertion that this
particular posterior occurs under H292.

### Relevance to H295

H295 preselects a claimant subset using a coarsened original-deck posterior
on attributed first-turn rank1/rank2/other actions and permits a private
all-remaining-copy certificate. The independent exact H295 census finds that
one or zero nominees always maximize the *specified* collision-penalized
objective among all 2^n possibilities for the frozen H292 population. Hence
the general formula above characterizes its local winning mechanism whenever
one seat is nominated, and when none is nominated only private certificates
contribute. More public nominees may be superior for other posteriors and
penalties, so there is no universal singleton-optimality claim.

**Boundary:** Near game end, an unauthorized player may be unable to suppress
target because they have no non-target alternative. In that case the zero
collision guarantee can fail. The proof is explicitly conditioned on the
ability to discard non-target cards, which holds during the H295 turn TWO.

[Executable 4/5/6/m=1..3 arbitrary-posterior identity checker](h296_certificate_nomination_theorem.py).
This is a structural result about legal distributed target nomination,
not an omniscient playbook or a whole-game solution.
