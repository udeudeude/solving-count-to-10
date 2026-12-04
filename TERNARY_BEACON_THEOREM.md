# Three-symbol opening beacon: a larger code with more noise

*2026-12-04, session 56. Primary variant: SIX STANDARD (one card per active
seat). Cross-variant combinatorics for FOUR/FIVE STANDARD are separate
mathematical observations, not empirical strategies.*

## Protocol

Under the pre-agreed first-round RebalancedSix decision, seat 0, when it
would play **1** and privately holds **exactly one 1**, instead reveals the
first available value in the agreed ordering **10, 9, 8**. If none is held,
it follows RebalancedSix. To keep these announcements unambiguous whenever
possible, any natural 8/9/10 opening at seat 0 is replaced by the smallest
non-8/9/10 card available. If the whole hand consists only of 8/9/10, the
seat must choose a reserved value; it chooses the smallest one other than
10. Public first-round actions are attributable.

After an opening stalled at 1, if seat 0 showed an 8/9/10, in round two
seat 0 plays its retained 1 **if it actually has one**. Every other seat
that would normally play 1 chooses its ordinary alternative with all 1s
excluded. This decision needs only the player's own hand and the public
transcript. All later actions revert to RebalancedSix. The six-player
hands each contain five cards, so other players always have alternatives
to 1 in round two.

A second predeclared variant uses 10, 8, 9 priority. Neither policy
examines an actual opponent's hidden hand, speaks after dealing, or
reveals a hand. Each active player reveals exactly one card each round.

## Theorem: exact physical signaling masses

Seat 0's RebalancedSix first-round owner row is
`(0,4,2,5,1,5,5,5,2,3)`. It owns 1, but neither 8, 9 nor 10.
A hand with exactly one 1 would therefore normally open with 1,
**except** when it also contains all three copies of 2 or all three
copies of 3, which wins certificate priority. An opening 1 under the
protocol is never itself a beacon.

For each newly considered high symbol `s`, after excluding all higher
priority symbols, there are respectively `k=27,24,21` allowable
physical non-1 cards. With 3 physical copies of the retained 1,
the number of potential candidate hands is

`3 [C(k,4) - C(k-3,4)]`.

Exactly 18 of those hands have a three-copy 2 or 3 certificate, so the
actual successive true-beacon populations are

| Codeword | Exactly true initial hands |
| --- | ---: |
| 10 | 20,754 |
| 9 (or 8 when second) | 13,905 |
| 8 (or 9 when third) | 8,757 |
| **Total** | **43,416** |

This is 25.266% more true beacon opportunities than the previous
10-or-9 protocol's 34,659.

A false codeword occurs only if the five-card hand lies entirely in
the nine physical copies of 8, 9 and 10: there is no nonreserved escape.
There are exactly `C(9,5)=126` such physical hands. Of those, 120
contain an 8 and emit 8; the remaining `C(6,5)=6` emit 9.
**Ten remains an exact, zero-error certificate.** Total beacon-symbol
occurrences are 43,542, of which 126 are false:
**0.28938% false among observed signals** (not 0.28938% among all deals).
All 142,506 physical five-card hands were exhaustively enumerated in an
independent skeptical test using a separately implemented first-round
owner rule.

The general no-escape obstruction for `m` reserved values and `h`
cards, each value represented by three physical copies, is
`C(3m,h)` if `3m >= h`, otherwise zero. In FOUR STANDARD, two
symbols have **zero** no-escape hands because hand sizes are 7 or 8,
but three symbols have **36** for a seven-card hand or **9** for an
eight-card hand. In FIVE STANDARD (six cards), the corresponding
numbers are 1 and 84. In SIX STANDARD (five cards), they are 6 and
126. These figures are **physical support counts**, not observed
win probabilities or impossibility of sophisticated multi-round codes.

## End-to-end observation: local independent engine

An independently written minimal six-player simulator reproduced all
three previously published 50,000-deal results on seed range
223600000..223649999 *exactly*:
10-only 7,062; 10-or-8 7,206; 10-or-9 7,205.
This was a **parity check on an already-used cohort**, not new validation.
The new third-symbol variants won 7,293 (10,9,8) and 7,294 (10,8,9)
on those same development deals, but these results are not holdouts.

The unchanged policies were next compared on two fresh, nonoverlapping
local 50,000-deal paired cohorts, fixed before examination. Each
comparison uses the identical shuffled 30-card deck across strategies.

| SIX STANDARD policy | 231600000 cohort | 232600000 cohort | 100,000 pooled |
| --- | ---: | ---: | ---: |
| Original 10-only beacon | 7,072 | 6,969 | 14,041 |
| 10-or-8 | 7,158 | 7,099 | 14,257 |
| 10-or-9 | 7,212 | 7,167 | 14,379 |
| **10,9,8 triple** | **7,281** | **7,199** | **14,480** |
| 10,8,9 triple | 7,264 | 7,194 | 14,458 |

Against the stronger incumbent two-symbol 10-or-9, the 10,9,8 triple
rescued 350 and regressed 281 deals in the first cohort, and rescued
344 and regressed 312 in the second. Pooled **+0.101 percentage points,
approximate paired 95% half-width 0.0703 points**. Both point estimates
have the same sign; the second cohort alone is inconclusive.
Against the 10-only beacon the pooled gain was **+0.439 points**;
against 10-or-8 **+0.223 points**. The ordering of the two triple
priorities is unresolved. These are **empirical results**, not proofs
of universal optimality.

The opening's higher false-symbol fraction (0.289% versus 0.0173%
for two symbols) did not erase the gains in these cohorts.
A further *previously unused by local development* pair of source-engine
50,000-deal holdouts, seed ranges 233600000 and 234600000, was frozen
in [GitHub Actions run 47374840793](https://github.com/udeudeude/solving-count-to-10/actions/runs/47374840793).
**All three workflow jobs PASSED**, including 29 skeptical tests and
the two independent 50,000-deal source-engine experiments. Tests verify
complete one-card physical play for FOUR, FIVE and SIX and 126 legal
exception continuations.

| SIX STANDARD strategy | Holdout A wins | Holdout B wins | Pooled /100,000 |
| --- | ---: | ---: | ---: |
| 10 only | 7,046 | 7,092 | 14,138 |
| 10 then 8 | 7,156 | 7,188 | 14,344 |
| 10 then 9 | 7,284 | 7,258 | 14,542 |
| **10,9,8 triple** | **7,355** | **7,314** | **14,669** |
| 10,8,9 triple | 7,327 | 7,303 | 14,630 |

**New triple versus prior best simple 10-or-9:** Cohort A
+0.142 +/-0.100 percentage points (362 rescues /291 regressions);
cohort B +0.112 +/-0.101 (361/305). Pooled +**0.127 +/-0.0712**
percentage points, **723 rescues and 596 regressions**. The
independent confirmation and initial local two-cohort comparisons all
favor 10,9,8, although no result proves dominance on every deal.
Direct holdout rescue witnesses: 233600111 and 234600132.
Regression witnesses: 233600197 and 234600101.
The other triple priority also beat the previous two-symbol reference,
but its head-to-head ordering against 10,9,8 is unresolved.

**Champion status:** Promote 10,9,8 as the strongest independently
confirmed **SIMPLE six-player beacon-family protocol**; the separate
advanced SIX computational champion BestValueFourthSix (20.783%)
remains unchanged.

Examples from the two local new cohorts:
- Triple rescue versus 10-or-9: 231600011, 232600049.
- Triple regression versus 10-or-9: 231600048, 232600433.

## Research judgment and unorthodox ledger

1. **More errors can improve communication's net value.** The
   three-symbol beacon has 21-fold more false-signal hands than the
   two-symbol beacon, yet raises whole-game wins in two paired cohorts.
   This is an empirically supported conjecture pending independent
   source-engine confirmation, not a theorem about optimal signaling.
2. **Four-player zero-error two-symbol signaling is physically
   possible, but the third symbol breaks the guarantee.** Proved
   by the hand-size obstruction; practical four-player value is open.
3. **The important variable may be *which cards* encode, not merely
   their Shannon information.** Both triple priorities produce the
   same exact signaling frequencies, but select different cards on
   some hands. Predeclare matched-hand conditional comparisons and
   final win-rate holdouts before any new ranking claims.
4. **Downstream posterior conditioning is mandatory.** All three
   attributed signal values and 126 false opening hands must be
   included in a legal Bayesian model. Do not reuse previous
   two-symbol posterior tables.

Computational champions remain FOUR PluralityRescue, FIVE FifthFive,
SIX BestValueFourthSix; this experiment compares **simple six-player
opening protocols only**.
