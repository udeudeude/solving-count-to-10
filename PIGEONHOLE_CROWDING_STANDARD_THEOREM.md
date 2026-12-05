# H94: Forced-collision pigeonhole certificate for a final physical number

**Status:** Exact combinatorial impossibility certificate and prospective
playable one-card shield, subject to independent source-engine verification.
This is a new *different* obstruction beyond the existing H92 private
numerical monopoly and public distance checks. It does not by itself
guarantee more victories.

## Derivation

Suppose there are `m` active seats, each obliged to reveal one card
simultaneously. Seat p privately holds the **last remaining physical copy**
of a proposed number `v >= t`, where t is the current target. The deck
contains three physical copies of each 1..10; previous attributable
reveals are public.

The set `S = {t,...,v-1}` contains `k = v-t` required prior values.
For v to count **in this round**, each number in S must appear exactly
once, and p's v must also appear once. Thus the other `m-1` seats must
use `k` slots on distinct required numbers and the remaining
`s = m-1-k` seats must reveal **cards outside S and outside {v}**.
No duplicate of a required number can be used as a spare without
stopping the counting chain before v.

The acting seat can calculate from **own hand and public history only**

`R_w = 3 - publicly_seen(w) - own_unplayed_count(w)`,

the physical number of w-cards still in **other** players' hands. Let

`F = sum(R_w for w not in S union {v})`.

If (i) v is the publicly certified last copy, (ii) each u in S has at
least one possible card outside p's hand (avoiding overlap with prior H92
private-monopoly certification), (iii) `0 < s`, but **(iv) `F < s`**,
the other players cannot supply enough harmless spare plays. At least one
required number must collide, even in an omniscient assignment. Therefore
v cannot be counted this round. Spending the last v is irreversible and
prevents winning in every later round, independently of the opponents'
actual hidden distribution.

This is not the ordinary H92 capacity obstruction (`k >= m`) or the
H92 monopoly obstruction (`R_u = 0`). It derives instead from
**excess forced duplication among mandatory simultaneously active seats**.
The private count is a conservative upper bound on available fillers: it
does not require knowing which other seat holds each card.

## Fully specified counting witness

At FOUR's seventh round, take p's residual hand `(1,10)`,
target `t=9`, with publicly seen totals equal to the full deck minus
the six remaining cards `[1,10,9,9,9,2]`. Other players have exactly
`9,9,9,2` across three active seats. The final 10 is privately in p's
hand, but another player could supply 9, so H92 detects neither too-far
nor private monopoly. Nevertheless, to count 10 at once the other
three seats must reveal exactly one 9 and **two non-9 fillers**. Only
one non-9 card is available among the others. The 9 necessarily collides.
This is a card-multiset witness to the combinatorial theorem, *not* a
claim that the constructed public order is a realized champion trace.

## Legal strategy and no-regression

[PigeonholeShield](pigeonhole_crowding_standard.py) wraps the **currently
established** FOUR/FIVE/SIX champion, follows it unchanged until a
valid H94 certificate is obtained, and then discards another available
own card, preferring obsolete values to retain v for a later round.
If a physical deal would have won under the established champion,
the first altered play could not have discarded an impossible-to-count
last v. Thus the original policy could not win that deal, a
contradiction. Therefore this *new* shield is **pointwise non-regressive
relative to its existing champion**, unlike alternative H93 fallbacks
which are not ordered against one another.

This lemma is about keeping established wins; whether a different card
saves any additional games is empirical. The shield never reveals,
inspects or consults other remaining hands, allows no communication
after dealing, uses exactly one attributable play for every active
seat, and computes `m` correctly for FOUR's unequal final hands.

## Falsification and experiments

A skeptical test must exhibit a feasible physical-card count where H94
fires but the original H92 certificate does not, test a nearby
noncertificate, and audit actual source-engine histories independently.
Exploratory paired-seed simulation is required for all 4/5/6 STANDARD
counts. A positive exploratory result requires a separately frozen,
untouched physical holdout before champion promotion. A zero-gain
result is scientifically useful because it constrains the reach of
last-copy local repairs.


## Constructive source-game validation, not merely a count argument

The [fully specified legal witness](test_pigeonhole_constructive_witness.py)
was verified by the [independent original-game skeptical workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/47514843799), all tests PASS.
Take a FOUR physical deal formed by six preagreed 4-seat rounds:

    (1,2,3,4), (5,6,7,8), (1,2,3,3),
    (4,4,5,5), (6,6,7,7), (8,8,10,10).

Each of the four seats receives its six scheduled cards initially, plus
residual private hands `(1,10), (2,9), (9), (9)`, respectively. These
hands have the correct 8/8/7/7 lengths and contain exactly three physical
copies of every number 1 through 10. The six simultaneous rounds leave
current target 9; all prior moves are attributable. A prearranged scripted
reference policy that chooses seventh-round `(10,2,9,9)` necessarily loses:
9 collides, the sole 10 is spent, and final `(1,9)` cannot count 10.
The H94 legal shield instead changes seat 0's seventh-round play to 1,
producing `(1,2,9,9)`; then two remaining long-hand seats reveal
`(10,9)` in round eight, both singleton, advancing the count to 11 and
**winning**. This proves strict rescue is possible in the original model,
with no discussion, absent hidden-hand leaks and no hand reveal.

The scripted reference is a universal deterministic policy using only
round number, own hand, and seat, with a legal fallback. It is **not**
the current advanced champion and is **not** representative evidence of
population-level improvements. In two independent advanced FOUR
2,500-development cohorts, there were zero H94 activations and zero
extra wins; [all FOUR and skeptical jobs passed](https://github.com/udeudeude/solving-count-to-10/actions/runs/47514706736).
