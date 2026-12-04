# Exact frequency of the six-player first-round target sacrifice

For six-player STANDARD, deal five cards to each seat from three
physically distinct copies of each value 1 through 10. The validated
opening exception applies to player 0 on the first round only when:

- the player has exactly one 1 and at least one 10;
- RebalancedSix would otherwise play 1; and
- the player therefore substitutes 10 for 1.

The first-round RebalancedSix book assigns 1 to player 0. With a
singleton 1 in that player's hand, no assigned useful number can
outrank 1. However, its higher-priority private monopoly-certificate
rule overrides ownership if player 0 holds all three copies of 2 or
all three copies of 3. Those are the only obstructions to the gate
when exactly one 1 is held.

## Exact enumeration theorem

Among all equally likely physical five-card hands of player 0, the
number meeting the singleton-1 and at-least-one-10 conditions is

$$
3\left[\binom{27}{4}-\binom{24}{4}\right]=20{,}772.
$$

Three choices select the sole physical 1; the remaining four cards
come from 27 non-1 cards, excluding the 24 non-1, non-10 cards if
no 10 was drawn.

Of these, the obstructed hands contain either all three 2s or all
three 3s, plus exactly one 10 and one 1. They have

$$
2\times3\times3=18
$$

physical possibilities. The two obstruction types are disjoint because
only four slots remain after the singleton 1.

Thus the opening rule changes player 0's first card on exactly

$$
20{,}772-18=20{,}754
$$

of the $\binom{30}{5}=142{,}506$ physical five-card hands:

$$
\Pr(\text{opening sacrifices 10})
=\frac{20{,}754}{142{,}506}
\approx\boxed{14.5635973\%}.
$$

This is an *exact theorem*, not a simulation estimate. A completely
separate exhaustive enumeration of all 142,506 physical hands, plus
the repository-engine policy check in `test_exact_yield_trigger.py`,
confirms exactly 20,754 eligible hands and 18 monopoly-certificate
exceptions.

The prior 50,000-deal six-player mechanism holdout observed 7,274
qualifying hands (14.548%), consistent with this population frequency.
The new theorem does not imply that any qualifying hand benefits:
whether yielding is better in a particular deal depends on other
simultaneous plays and future consequences. But it rigorously bounds
the proportion of deals whose outcomes the sacrifice exception can
change. The independently measured whole-game gain for the combined
RebalancedSix+yield simple protocol was +0.3567 percentage points.
The exact gate rate clarifies why a noticeable effect *among triggered
hands* can yield only a modest unconditional benefit.

### Broader implication

The strategy is a controlled intervention in approximately one out of
seven deals, rather than a general preference for playing useless tens.
Its occasional deliberate waste is reconciled with the monopoly-certificate
rule: a provably exclusive future 2 or 3 still takes precedence, precisely
in the 18 excluded physical hands. This exposes an interaction between
two otherwise distinct coordination ideas.
