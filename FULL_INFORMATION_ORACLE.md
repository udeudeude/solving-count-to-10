> **CORRECTED December 13 H619 FOUR STANDARD SEVEN-ROUND LIMIT:** Earlier generic full-deck omniscient replay and search functions permitted the TWO unplayed long-seat cards to count in an eighth row. That is NOT a real game round. [H619's exact original 30-card counterexample and corrected three-oracle source](H619_FOUR_PHANTOM_ROUND_ORACLE_REPAIR.md) exhibit a publicly attributable schedule with target only 10 after legal row7 but 11 after the *illegal* eighth extension. Solvers now may use all-eight-row bookkeeping to allocate all thirty physical cards, but must demand success **within the first seven rows for FOUR**, six for FIVE and five for SIX. Earlier FOUR quantitative omniscient claims produced without an explicit legal seven-row deadline require verification under corrected code; neither prior legal championship results nor genuinely seven-row feasibility certificates are automatically invalidated. H619 dedicated skeptical job [here](https://github.com/udeudeude/solving-count-to-10/actions/runs/49077125814); do not describe as PASSED until source confirms.

# Global full-information oracle and two-round feasibility

**Important distinction:** This oracle sees every player's unplayed cards. It is
a deliberately *illegal*, centralized upper bound, not a suggested human or
decentralized protocol. The STANDARD simulator still requires one physical
card from every active player per simultaneous round. FOUR has initial hand
sizes 8,8,7,7; FIVE has six each; SIX has five each. Three copies of each
number 1..10 are dealt.

## Exact optimization formulation (theorem)

Let \(x_{prv}=1\) indicate that player \(p\) reveals value \(v\)
in round \(r\). Every active player has exactly one such value per round,
and the sum over rounds equals the exact number of physical copies in that
player's initial hand. Let \(y_{vr}=1\) mean that value \(v\) has a
*designated counting occurrence* in round \(r\).

Require:

1. For each number 1..10, exactly one \(y_{vr}\) is 1.
2. The designated counting round of \(v\) is at most the designated
   counting round of \(v+1\).
3. Whenever \(y_{vr}=1\), exactly **one** player reveals \(v\)
   during round \(r\).
4. Every player-card copy is used, including cards in rounds after an
   already attained victory (a mathematical extension of a finished game).

The mixed-integer formulation in
[global_oracle.py](global_oracle.py) is **equivalent** to the existence
of a winning omniscient schedule. Necessity: a successful physical play
has a uniquely revealed occurrence of each number at a nondecreasing
sequence of rounds; the remaining cards can be scheduled arbitrarily
after the real game ends. Sufficiency: if all these counting occurrences
exist, the target inductively reaches 11 on or before the final designated
round. If incidental earlier unique reveals advance it faster, that cannot
prevent victory. The separate replay checks constructed schedules.

A successful integer solve is a constructive *proof for that hand*.
A mathematically certified infeasible integer program proves impossibility
for that hand and deadline. A solver timeout or unknown status is **not**
a loss. Optimizing this full-information upper bound does not prescribe
any action using actual opposing hands.

## Exact independent two-round checker

Two rounds can each count at most one card per player. Therefore FIVE
must count precisely 1..5 in round 1 and 6..10 in round 2. SIX can
finish round 1 at target 5, 6, or 7, counting respectively 1..4,
1..5, or 1..6, then complete the remaining consecutive values in round 2.

[two_round_independent.py](two_round_independent.py) enumerates *every*
possible first-round reveal (one held number per seat). For each first
round whose target is sufficiently advanced, it computes a distinct-seat
assignment for all remaining target numbers. Each unused second-round
seat must have an obsolete filler number strictly below the new target.
This exact matching condition is **necessary and sufficient** for a
two-round victory, because all players remain active for the first two
rounds. This checker does not use the mixed-integer program, and its
witnesses are independently replayed.

## Predeclared numerical studies (December 4, 2026)

Development sanity cohort: seeds 136500000..136500249 and
136600000..136600249, with 230/250 FIVE and 249/250 SIX two-round
feasible. The independently disjoint, larger cohort was fixed at
137500000..137519999 and 137600000..137619999 **before examining it**.

| Variant | Exact two-round feasible / 20,000 | Rate | Certified impossible |
|---|---:|---:|---:|
| FIVE | 18,239 | 91.195% | 1,761 |
| SIX | 19,982 | 99.910% | 18 |

These are **omniscient** short-schedule ceilings, not success rates of any
legal strategy. The counts use exhaustive first-round choices and matching;
there are no unresolved timeouts. SIX failure witness seed 137600549;
FIVE failure seed 137500004. Independent integer-model agreement was
checked for other development failures; a reproducible repository workflow
is attached for a fresh independent replication.

For FOUR, the physical minimum is three rounds because two rounds reveal
at most 8 cards. A new 45-deal feasibility sanity check on 137400000..
137400044 produced 40 certified three-round wins and five unresolved
solver-limit states at a short 0.5-second limit; these are **not**
certified failures. Earlier independent FOUR witness seed 136400038 is
*provably not* three-round feasible but *is* four-round feasible.
This illustrates that finishing in the minimum number of rounds is not
universal.

A mathematical lower bound on the true (full-horizon) omniscient win
probability is at least the corresponding two-round feasibility rate.
It is **not an upper bound** on success if more rounds are permitted.
Consequently there is an enormous physical-versus-coordination gap,
especially in SIX, that cannot be blamed on scarce physically winning
deals. These estimates are based on pseudorandom dealt hands, not a proof
of universal solvability. Whether *every* initial deal can be won by an
omniscient team remains an open mathematical question.

## Research judgment and unusual hypothesis H45

**Counterintuitive hypothesis:** although SIX's legal decentralized
champion wins only about one fifth of games, almost all initial SIX deals
permit an omniscient win within only *two* rounds. **Confirmed
empirically on 20,000 hands by exact enumeration** (19,982/20,000).
That exposes an information-coordination bottleneck, not an inherent
shortage of card configurations. A plausible next move is to design
opening messages as an *approximate decentralized matching solver*,
rather than optimizing local target collisions.

Do **not** compare oracle rates directly to champion rates from other
seed cohorts as a measured paired treatment effect. A proper paired
comparison and useful decentralized signaling protocol are still needed.


## Why the rare minimum-round failures happen

The exhaustive checker provides a useful *bottleneck decomposition*. In
the disjoint 20,000-deal development-confirmation cohorts:

| Count | No first round can reach the required target | At least one adequate first round exists, but every second-round matching fails |
|---|---:|---:|
| FIVE | 995 | 766 |
| SIX | 1 | 17 |

The classes are exact, disjoint, and exhaustive among minimum-two-round
failures. SIX's rare failures are overwhelmingly **not** caused by an
inability to count four early values immediately. They arise because
an otherwise productive first-round assignment leaves the second
round without a compatible perfect matching and safe filler plays.

Two concrete *proof witnesses* illustrate the mechanisms.

- SIX seed `137600549`: all three copies of numbers 1,2,3,4
  are confined to only seats 1,2,3. Four distinct numbers cannot be
  uniquely revealed by three seats in one round (Hall's marriage
  obstruction). Since the second round can count at most six
  values, the game is necessarily unwinnable within two rounds.
  It **is** solvable over its full five-round horizon.
- FIVE seed `137500004`: seat 2 holds no value 1..5.
  Five players must reveal 1..5 uniquely in round one of a two-round
  victory; this seat cannot contribute one, so completion in two
  rounds is impossible. This deal is also fully solvable with more
  rounds.

The second class is more subtle: SIX seed `137600893` has **105**
first-round announcements that complete at least 1..4; not one
permits a compatible second-round assignment. The limitation is
*temporal matching*, not merely ordinary first-round coverage.

**Implication for protocol design:** maximizing the number of early
completed values is not the same as preserving a feasible second-round
matching. The next genuinely new decentralized experiment should try
communicating or preserving *future matchability*, rather than only
current collision probability.
