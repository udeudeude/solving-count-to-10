# Initial duplicate occupancy: an exact opportunity bound

## Why two-card possession is tempting but not a certificate

The 30-card deck has three physically distinguishable copies of each number.
A public opening target's three copies occupy an unordered three-slot subset
of the thirty dealt card positions, each subset equally likely. For a hand-size
vector `s = (s_0,...,s_{n-1})`, a given number has **exactly two copies in
one seat** with probability

```
P(exact pair) = sum_i [C(s_i,2) * (30-s_i)] / C(30,3).
```

The probability all three copies belong to one seat is
`sum_i C(s_i,3)/C(30,3)`; these events are disjoint. Hence

```
P(some seat has 2+ copies of a fixed number) =
    sum_i [C(s_i,2)*(30-s_i)+C(s_i,3)] / C(30,3).
```

For the opening target, a designated *other* owner cannot have two
copies simultaneously. If seat `o` is designated to play that target, the
chance a NON-owner holds at least two copies equals the same sum
restricted to `i != o`. These are exact dealing probabilities, not
probabilities that overrides will improve results, nor predictions about
late-game remaining hands.

| Standard players | Hand sizes | Exactly a pair | All three | Any 2+ | 2+ with nonowner |
|---|---|---:|---:|---:|---:|
| 4 | 8,8,7,7 | 2198/4060 = 54.138% | 182/4060 = 4.483% | 2380/4060 = **58.621%** | 1708/4060 = 42.069% (owner with 8); 1862/4060 = 45.862% (owner with 7) |
| 5 | 6 each | 1800/4060 = 44.335% | 100/4060 = 2.463% | 1900/4060 = **46.798%** | 1520/4060 = **37.438%** |
| 6 | 5 each | 1500/4060 = 36.946% | 60/4060 = 1.478% | 1560/4060 = **38.424%** | 1300/4060 = **32.020%** |

This sharply contrasts with the rarity of complete three-copy monopoly certificates
in `PHASE_HORIZON_MATH.md`. A two-copy claimant is common, especially at the
beginning, but the third card may be in another player's hand. When the
prearranged target owner actually holds the third, unconditional double-target
overrides can create destructive collisions. Thus *availability of private
information* is not equivalent to *safe actionable coordination*.

## Predeclared experimental test, session 42

`double_target_standard.py` screened eight deterministic strategies per count:
earliest override rounds 0,2,3,4, with or without a previous-round stall
gate; each seat always observes only its own hand and public history.
The prior 4-player `PluralityRescue` is a positive control, not a candidate
to relearn on holdouts. Exactly 2,400 paired development deals per count,
with disjoint seed ranges, were run on GitHub. All four independent skeptical
tests passed, including physically replayed one-card histories for 4/5/6.

| Count | Unchanged simple wins | Best double-target wins | Paired exploratory difference |
|---|---:|---:|---:|
| 4 | 1,568/2,400 | 1,576/2,400 (round >=4) | +0.333 +/-0.529 pp |
| 5 | 690/2,400 | 708/2,400 (round >=0) | +0.750 +/-1.429 pp |
| 6 | 308/2,400 | 323/2,400 (round >=0) | +0.625 +/-0.761 pp |

None reached the precommitted 1.5-percentage-point training threshold
for FIVE or SIX (or 2 points for FOUR). These exploratory results are
statistically inconclusive and selected from eight alternatives per count;
no confirmatory holdout was spent and **no champion is promoted**.

One strong negative control: in FOUR, delaying an unconditional double-target
override until round 2 lost 69 net games (-2.875 +/-1.158 pp) on the very
same 2,400 hands, despite the round-4 late rescue's modest positive effect.
The result refutes the blanket hypothesis that possessing a private plurality
should always trump the prearranged ownership protocol.

Witnesses: FIVE early always seed 113500002 regressed but 113500000
rescued; SIX early always seed 113600007 regressed but 113600034 rescued.
Those publicly reproducible regression witnesses are not hidden-hand
signals available to players.

**Hypothesis ledger H42:** A two-copy target claimant might be a useful
unsolicited private signal because the event is common. Exact combinatorics
confirm the high *availability* of the signal, while paired game trials show
that the naive override is not a verified improvement for larger groups.
Investigate *publicly authorized* target rescue (e.g. an inferred vacancy)
rather than unconditional override. Do not optimize against the released
development seeds when evaluating that new family.
