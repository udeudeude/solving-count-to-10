# H481 frozen certificate-free terminal rank-10 mutex; H482 theorem

Frozen on December 11, 2026, before running any H481 full 300-game comparison.

## Why this was not tried earlier

The H480 theorem unwittingly proves a stronger opportunity: teammates do not need to RECEIVE a message about who holds 10 if they all preagree that the publicly fixed pilot (seat 0) is the only player allowed to proactively contribute 10 at the penultimate target-10 response. All other players choose their minimum. The pilot itself knows whether it holds 10. Therefore the pilot never has to transmit the bit through two costly earlier obsolete-card plays. The team uses no after-deal verbal communication, no hand reveal, no inaccessible hidden cards and no Bayesian posterior conditioned on a changed opening.

This is different from H479. In H479's original full comparative run, FIVE original jobs failed with old-posterior assertions, but one SIX block completed with champion 78/300 versus signaling 73/300 (zero rescues, five regressions). No complete H479 six-block outcome is claimed. The failed experiment motivates this genuinely newly frozen, no-signal candidate on entirely new deals.

## H482 exact theorem

At FIVE/SIX's penultimate selectable round every seat has exactly TWO cards and there is ONE forced final round. Suppose current target is 10. Write c_i for seat i's remaining number of 10s, with c_i in {0,1,2}, and sum(c_i) <= 3 because the original deck has three tens.

ALL_MIN: every seat selects its minimum card.
PILOT: seat 0 selects 10 if privately held; everyone else selects their minimum card. If seat 0 has no 10, it selects its minimum too.

All non-10 cards are less than 10, so a nonpilot plays 10 at the response iff it has TWO 10s. There can be at most ONE such double-holder, because at most three 10s survive. ALL_MIN succeeds by the end of the forced last round iff (a) some player has two 10s and plays one uniquely on the response, or (b) exactly one 10 survives, so it is uniquely forced in the last row. PILOT is identical when c_0=0. When c_0>0, it wins: either the pilot plays the unique 10 immediately, or one other double-holder collides at the response; then exactly one 10 survives and wins compulsorily on the last row. Thus **PILOT weakly dominates ALL_MIN, pointwise, over every possible hidden ten-allocation**, and is strictly better if the pilot has a 10 while ALL_MIN's otherwise split-singleton tens would collide on the last row. This is NOT pointwise dominance against the existing Bayesian champion.

Independently enumerating every vector c in {0,1,2}^N with 1 <= sum(c) <= 3 yields:

| Variant | Abstract ownership states | ALL_MIN wins | PILOT wins | Strict PILOT repairs | PILOT regressions |
| :--- | ---: | ---: | ---: | ---: | ---: |
| FIVE | 50 | 30 | 40 | 10 | 0 |
| SIX | 77 | 42 | 57 | 15 | 0 |

These states are equally counted combinatorial classes, **not probabilistically weighted deals, not champion-conditioned opportunities, and not measured game wins**. A separate physical two-row scorer verifies every state. FOUR does NOT satisfy the theorem: two short seats have only one forced card on round seven. Seat 0 holding 10 may still collide with a forced short-seat 10, and no eighth round exists.

## Prospective empirical falsifier

Three arms (qualified incumbent, ALL_MIN, PILOT) on exactly matched NEW original shuffled deals. All use identical qualified champion moves until target exactly 10 at the response round: FOUR row7 (exploratory negative-control geometry), FIVE row5, SIX row4. On this single special row, ALL_MIN has all active seats choose their minimum, PILOT makes seat 0 claim 10 if held and the rest choose minimum. In FIVE/SIX, everyone has one forced card on the final row; return this physical card directly rather than passing a changed prefix to any old champion posterior. Every action uses just own hand, public target, public attributable history, player index and preagreed policy.

Two genuinely fresh, disjoint 300-game paired **development** blocks per standard variant:
FOUR 20408740000 and 20408741000; FIVE 20408750000 and 20408751000; SIX 20408760000 and 20408761000. Preserve literal winner arrays, resuscitations/regressions, target10 encounter frequency, and pilot ownership only as a postgame auditor statistic. Independently physically replay every game. Prospectively, PILOT may advance only if BOTH blocks individually exceed champion wins AND pooled two-sided discordant exact probability is below .0025, followed by a separately frozen virgin championship holdout. These runs do not consume existing holdouts. ALL_MIN is a structural control, not eligible for automatic promotion.

The new idea is genuinely contrary to H479: one of the most valuable effects of a private bit might be obtainable by coordinating actions WITHOUT sending the bit. The possible cost is making nonpilot players avoid 10 when seat 0 does NOT own a 10. That cost can make the entire original-game strategy worse even though PILOT strictly beats ALL_MIN at target 10. The research must measure this rather than infer victory improvement from the theorem.

## Initial status

Source h481_certificate_free_ten_mutex.py, skeptical tests test_h481_certificate_free_ten_mutex.py and six-block GitHub workflow h481-certificate-free-ten-mutex.yml. No full original-game outcome asserted in this frozen document. H479 five failing original jobs are not wins/losses; the single completed SIX cohort is a genuine negative exploratory observation, not a valid full completed H479 trial.
