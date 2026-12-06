# H137 completed: Early rank deaths are locally reparable, but not yet decentralized

**All seven source-audited jobs passed on 2026-12-06 UTC:**
[H137 skeptical tests and 12,000 original physical deals](https://github.com/udeudeude/solving-count-to-10/actions/runs/47598184306).

## Prespecified question and exact mathematical scope

For the FIRST round in which an unattained future rank becomes publicly
exhausted, preserve all prior public history and all but one (or two) of the
simultaneous ACTUAL choices, then exhaust physical alternative picks in the
selected seats' real hands. Change degree 1 means some one-seat substitution
eliminates **every** still-unpassed fully spent rank *at that round*, once
the recalculated simultaneous target is accounted for. Degree 2 means no
one-seat action works but a two-seat substitution does. Degree 3+ means
neither suffices. This is an exact local attribution, NOT a game victory.

**Crucial separation:** the offline auditor knows every physical hand and
every other actual current choice. REAL players know only their own hand and
past attributable plays. The auditor's proposed alternate picks are NOT
legal advice to a live player, not an achievable win rate, and not evidence
that any revised decentralized policy would win the counterfactual deal.

## Replicated descriptive findings

Two disjoint 2,000-deal original physical cohorts for each one-card count;
no 3-player two-distinct-card work, no tuning on these seeds.

| STANDARD | Fatal publicly exhausted ranks: deals / 4,000 | One-seat locally avertable | Exactly two seats necessary (and sufficient) | No repair using <=2 seats |
|---|---:|---:|---:|---:|
| FOUR | 903 (22.575%) | **890 (98.56% of fatal)** | 13 | 0 |
| FIVE | 1,990 (49.750%) | **1,894 (95.18% of fatal)** | 91 | 5 |
| SIX | 2,340 (58.500%) | **2,168 (92.65% of fatal)** | 168 | 4 |

One-seat percentages are descriptive conditional proportions, NOT
improvements in the overall win rates. Identical mechanism replicated
across both physical cohorts:

| Count | First cohort: fatal / degree 1 / degree 2 / degree 3+ | Second cohort |
|---|---|---|
| FOUR | 449 / 442 / 7 / 0 | 454 / 448 / 6 / 0 |
| FIVE | 1,013 / 966 / 45 / 2 | 977 / 928 / 46 / 3 |
| SIX | 1,166 / 1,084 / 79 / 3 | 1,174 / 1,084 / 89 / 1 |

The THREE most striking counterintuitive results:
1. A vast majority of these doomed openings have a *local one-person physical escape*, despite the simultaneous no-discussion rule. A mathematical escape does not mean anyone can **identify it without knowing the other picks**.
2. SIX has the largest share of **collective collisions**, contrary to a pure last-visible-copy narrative: at the first fatal event, 1,621/2,759 newly exhausted rank-events (58.75%) involved **two or three copies played in the SAME simultaneous round**. The corresponding ratios: FOUR 449/966 (46.48%), FIVE 898/2,329 (38.56%). Rank-events can exceed doomed deals because one round may exhaust multiple numbers simultaneously.
3. Even multi-copy collisions generally admit a one-seat physical deferral in that *same round*; avoiding another immediately fatal rank is the extra restriction that makes some cases require two coordinated alterations.

First death by public opening round, replicated cohort totals:

| Count | Round 1 | Round 2 | Round 3 | Round 4 | Round 5 | Round 6 |
|---|---:|---:|---:|---:|---:|---:|
| FOUR | 26 | 69 | 182 | 234 | 240 | 152 |
| FIVE | 127 | 434 | 750 | 679 | - | - |
| SIX | 446 | 1,036 | 858 | - | - | - |

A note on certainty: conditional on each frozen physical deal and action,
the computed local minimal degree is exact by finite enumeration. The
cross-deal frequencies are empirical observations from a reproducible
sample, with uncertainty; the observed intervention is not a playable
protocol nor a causal estimate of eventual win-rate gain.

## Audited witnesses

- FOUR degree-one physical seed 871400001, public round 4:
  seat 0 could select number 6 instead. A genuinely degree-two case:
  871400090, round 3, change seats 0 and 1 to 7 and 1.
- FIVE degree-one seed 871500000, round 3, seat 0 to rank 6;
  degree-two seed 871500127, round 4;
  no one/two-seat prevention at seed 871500110, round 3.
- SIX degree-one seed 871600002, round 1, seat 1 to rank 4;
  degree-two seed 871600008, round 3;
  no one/two-seat prevention at seed 871600370, round 3.
  In the second cohort, degree-three-plus witness 872601733.
  All are numerical local counterfactuals on physically dealt source hands,
  not claimed actual rescues or extra champion wins.

## Interpretation and next experiments

**New protocol design target:** publicly precommit a rank ownership/deferral
mechanism that avoids simultaneous destruction of multiple copies of the
same future-needed number, without receiving any current opponent choice.
Aim first at SIX rounds one and two (1,482/2,340 fatal events on this
sample) and FIVE rounds two/three; for FOUR focus rounds three-five.
Contrast a collision-specific predeal ownership convention with publicly
vetoing the known third copy. Evaluate end-to-end original-source paired
physical victory rates, not local rescue counts. Maintain a separate
holdout not used for policy selection, and support fallbacks whenever
modified opening history contradicts earlier exact posterior likelihood.

**Wild ledger outcomes:** H137a high simultaneous-collision prevalence
confirmed descriptively for SIX and FIVE, strongest in SIX; H137b single
changed card sufficient in over 92% of locally doomed events for every
player count, confirmed within the defined offline intervention metric;
H137c timing differs markedly by count, also observed. Whether a truly
decentralized protocol can realize any of these improvements is OPEN.
Mathematical exactness of the local enumerator does not imply statistical
confidence in a policy's rate, nor an omniscient strategy can be played.

[Algorithm](h137_fatal_collision_standard.py) ·
[Independent brute skeptic and source tests](test_h137_fatal_collision_standard.py) ·
[Registered question/proof](H137_FATAL_COLLISION_THEOREM.md).
**No new champion:** FOUR H129, FIVE H127, SIX H126; the seven-day pilot
still has eight independently confirmed improvements.
