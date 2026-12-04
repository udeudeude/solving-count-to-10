# Exact fifth-responder theorem for five-player STANDARD

## Information and game state

After four simultaneous one-card rounds of the **fixed** `five_champion()`
opening, each of the five seats has precisely two remaining cards. Every
player observes the attributable public transcript `H`, the count `t`, and
only their own pair `h_p`. The last two rounds consist of one voluntary
card choice for each seat and a final compulsory reveal.

The established four-specialist policy `FourthFive` fixes the fifth-round
actions of the two `JointFive` seats, the `ThirdFive` seat, and the fourth
seat. Each is a deterministic function of its **own** pair and `H`. Their
contingent tables can be reconstructed from public information without
revealing which hypothetical private pair any actual teammate holds.

For the sole fifth seat `p`, let `W(H,h_p,h_{-p})` be the exact
physical-copy-weighted posterior over opponents' unordered two-card hands,
restricted to deals that reproduce all four opening rounds. The numerator
uses the full deck (three physical copies of each value); at most 2,520
physically distinct allocations of the other eight cards exist before the
opening-compatibility restrictions.

Let `f` be the binary terminal objective evaluated by the exact simultaneous
round-five plays plus compulsory round-six reveals, and let
`a_{-p}(H,h_{-p})` denote the *previous four teammates' already fixed*
contingent actions. For each own pair `h_p` and candidate card `a` in it:

```
S(H,h_p,a) = sum_{h_-p compatible with H,h_p}
                  W(H,h_p,h_-p) *
                  f(t, a, a_-p(H,h_-p), compulsory_last_round)
```

The fifth seat privately chooses the card maximizing `S`, breaking ties
in favor of `FourthFive`'s previous action. No other strategy or previous
round changes. Because the previous action is always among the legal choices,

```
E[win(FifthFive) | H,h_p] >= E[win(FourthFive) | H,h_p].
```

Average over the fifth seat's private pair conditional on public `H` to
obtain the same inequality given just `H`. Averaging over all openings
establishes **population expected noninferiority under the specified model**.
This is not a statement of dealwise noninferiority, global optimality, a
specific measured win rate, or a theorem about an alternative opening.

## Necessary skeptical checks

1. Existing opening identical for all players, fixed first four rounds.
2. Fifth role disjoint from the established four seats for every possible target.
3. Posterior normalized by exact hypergeometric physical-copy multiplicities;
   `fifth_scores(...,coordinated=False)` matches the independent
   `five_scores` computation.
4. Fourth teammate's public hypothetical contingency map matches actual
   FourthFive decisions for every tested compatible actual private pair.
5. Only the fifth seat can change its own fifth-round action. All other
   actions are functions of their own card pair and attributable public moves.
6. The full engine's one-card rule and independent public replay hold for
   four-, five-, and six-player STANDARD, including unequal four-player hands.

**Important discovered trap:** a pair may explain all moves of one seat in
isolation, but no *joint* assignment of the remaining physical cards can
explain every other seat. During development the hypothetical-fourth-seat
table raised `('no hypothetical hands for', p)` on such a locally compatible
but globally impossible pair. The public mapper now excludes precisely those
impossible hypotheticals. A genuinely observed private pair must remain
represented; tests check that. The initial development workflow failure
was preserved in Actions history, rather than mistaken for a negative win
result.

The computational policy remains impractical as an unaided table convention.
A positive independent holdout, if obtained, should be evaluated separately
from practical, simple protocols.
