# Public singleton prefetch: proof, inverse-action correction, and tests

**Scope:** FOUR, FIVE and SIX STANDARD, exactly one card per active
player per round, 30 physical cards with three copies of each number.
This is a legal prearranged protocol: each action depends only on own
cards, public attributable prior reveals, current target, and fixed seat.

## Exact facts

### 1. Recovering the current globally singleton target is already in the simple clock

If the public transcript has consumed two of the three copies of
current target `t`, the remaining target-holder can play their last copy
without collision. In the published simple MovingClock with horizon one,
this follows **already** from the private numerical monopoly certificate:
`hand.count(t) + public_count(t) == 3`. Therefore the putatively new
"singleton recovery" override is identical to the existing FOUR
RankedPluralityRescue and FIVE/SIX MovingClock controls on *every* legal
deal. The independent 20,000-deal source-engine experiments in each
variant confirmed zero changed transcripts. This should not be marketed
as a new invention.

An advanced Bayesian endgame may legitimately select a different card,
however. A local guarantee of advancing `t` is not a whole-game
noninferiority theorem for arbitrary policies or histories.

### 2. Prefetch of the sole copy of the immediate successor is a binary wager

Let `t` be the publicly uncounted current target at the start of
a simultaneous round. Suppose two copies of `t+1` have already been
publicly played, and the remaining holder elects to reveal `t+1`
now, with `t <= 9`.

The `t+1` revelation is necessarily unique. It is counted in this
same round **if and only if** exactly one active player simultaneously
reveals `t`. If so, the target advances at least through `t+1`.
If `t` is not revealed exactly once, the final physical `t+1`
has been consumed without being counted, so winning later is
mathematically impossible. Proof: the game's transition examines
uniqueness consecutively from current `t`; the deck has exactly
three copies of each number; no cards are returned.

This decision is a *two-sided, risk-bearing one-bit bet* on the other
players' simultaneous moves, not a safe monopoly rescue. The outcome
depends on the whole group's distributed coordination.

### 3. Rank-based absence messages must be conditioned on this new action

In RankedPluralityRescue, an ordinary high future reveal outside the
private target-certificate horizon is a valid certificate that more
preferred assigned future values were absent from that player's hand.
But `t+1` with two previously revealed copies can now be chosen
by the prefetch override even while higher-priority assigned future
cards are held. The old inverse-choice theorem **does not apply**
to that visible symbol. Inferring absence from it can make false
claims about unrevealed cards.

[PrefetchAwareRankedClock](prefetch_aware_standard.py) replays the
public history from its beginning, reproducing the dynamic owner
assignments and skipping rank-based inferences **only** for the
ambiguous `played == t+1 and prior_public_count[t+1] == 2` action.
All other originally sound deductions remain. It never examines
opponents' hands. Independent test auditors use actual hands *outside*
the policy to verify every publicly inferred absence against reality.

This is essential: a seemingly good win-rate increase obtained
with the **old**, now-invalid rank decoder is not a valid
evaluation of the intended certificate protocol.

### 4. New unorthodox extension: provably fatal distant singleton throws

If `A` active players each reveal exactly one card this round, then
at most `A` consecutive numbers can be counted. A card `v`
satisfying `v-t >= A` cannot be counted *this* round. If two copies
of `v` have already been shown and its last remaining copy is
revealed now, a future win is impossible. This is a rigorous
card-lifetime bound, not a policy improvement claim. An attempt
to protect such cards should be tested with a sound inverse-action
decoder, because choosing a different fallback likewise changes
what public reveals imply about private inventory.

## Experiments and safeguards

- [First factorial implementation](singleton_recovery_standard.py)
  and [skeptical tests](test_singleton_recovery_standard.py):
  exact singleton rescue, successor prefetch, and two-step prefetch,
  each against unchanged simple FOUR/FIVE/SIX controls; additionally
  compare endgame-only modifications to FifthFive and
  BestValueFourthSix using **unchanged earlier rounds**.
- [Source-conditioned implementation](prefetch_aware_standard.py)
  and [soundness tests](test_prefetch_aware_standard.py):
  correct the FOUR decoder and perform independent paired cohorts
  against RankedPluralityRescue, plus separate FIVE and SIX comparisons.
- All tests use `game.play(..., cards_per_turn=1)`, physical
  `game.deal` hands, the separate `independent_replay` auditor,
  public attribution, and no post-deal discussion.
- Development seed blocks (353x) must not be pooled with independent
  356x and 357x confirmation blocks when selecting an arm.
- FIVE/SIX simple reverse-clock controls are **not** the established
  advanced champions. Advanced policy outcomes must be reported
  separately and with their own paired uncertainty.

## Unorthodox hypotheses ledger

1. Replaying a collision after two target copies are spent will rescue
   simple-clock games: **rejected as already implemented**, exactly
   identical to the one-card numerical monopoly certificate.
2. Playing the unique `t+1` one round early will be disastrous:
   **genuine high-risk theoretical mechanism; preliminary simulation
   unexpectedly favors this wager against simple clocks**. An
   independently conditioned FOUR holdout is required before promotion.
3. More accurate prearranged signaling always permits us to retain the
   original rank-based public decoder: **false**; source-conditioned
   inverse-choice reasoning is indispensable.
4. A policy could protect the last copy of a number too far ahead to
   count this round: **exact inevitability theorem**, strategic value
   not yet established.


## Independent source-engine evidence (2026-12-04)

The first 20,000-deal paired developmental screen per count showed zero
changed transcripts for the plain singleton-rescue override, confirming
it was already implemented by the simple clocks' private numerical
certificates. Successor prefetch showed exploratory gains of +1.285
(FOUR), +1.750 (FIVE simple), and +0.925 (SIX simple) percentage points.
These figures were used to choose the one-step prefetch arm and are
NOT independent confirmations.

A critical decoder correction was needed. The original FOUR rank-based
absence rule is unsound if a player prefetches the globally singleton
target+1 and still holds preferred future cards. The fixed decoder in
prefetch_aware_standard.py withholds deductions specifically on this
publicly ambiguous action. The independent auditor caught **41 and 43**
false old-decoder absence assertions, respectively, in 100 audited deals
of each new FOUR cohort; **zero** with the corrected decoder.

[Independent confirmation](https://github.com/udeudeude/solving-count-to-10/actions/runs/47407840674):

| STANDARD comparison | Baseline wins | Prefetch wins | Gain +/-95% half-width (percentage points) |
|---|---:|---:|---:|
| FOUR A, 20,000 fresh deals | 13,501 | 13,755 | +1.270 +/-0.324 |
| FOUR B, 20,000 fresh deals | 13,393 | 13,727 | +1.670 +/-0.339 |
| **FOUR pooled, 40,000** | **26,894 (67.235%)** | **27,482 (68.705%)** | **+1.470 +/-0.234** |
| FIVE simple reverse, 20,000 | 5,726 | 6,078 | +1.760 +/-0.304 |
| SIX simple reverse, 20,000 | 1,874 | 2,050 | +0.880 +/-0.200 |

FOUR had 1,441 rescues and 853 regressions across the two holdouts.
This promotes a **new FOUR STANDARD champion, PrefetchAwareFour**,
implemented as the FOUR candidate in prefetch_aware_standard.py.
FIVE/SIX simple controls are not their advanced champions.

[New independent 8,000-deal mechanism audits per count](https://github.com/udeudeude/solving-count-to-10/actions/runs/47408186747)
confirmed the binary theorem and positive simple-policy direction.
Among deals with a first forced prefetch, the current target was
simultaneously unique in **1,529/2,058 (74.3%) FOUR**,
**1,455/2,307 (63.1%) FIVE** and **968/1,779 (54.4%) SIX**.
Every prefetch hit advanced at least two numbers; every miss made
future victory impossible. Total champion/control wins in those
audits were FOUR 5,502/5,333, FIVE 2,419/2,285, SIX 793/739.

The independent **advanced FIVE** holdout (1,500 deals, opening
four rounds held fixed) found FifthFive 538 versus forced prefetch
520 wins, **-1.200 +/-0.610 percentage points**. Overriding a
conditioned exact Bayesian endgame with a simple heuristic is harmful
in this tested scenario. This is an empirical contrast, not a universal
no-benefit theorem for optimized integrated successor signaling.
