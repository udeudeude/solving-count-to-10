# H495 frozen STANDARD last-copy preservation experiment

December 11, 2026. Frozen **before** inspecting any H495 original-deck outcomes.

## Motivation and independent evidence

H493's separately implemented full original-deck audit [passed all seven jobs](https://github.com/udeudeude/solving-count-to-10/actions/runs/48773814630). Across H492's 1,800 actual development games, the H492 "cert_cascade" intervention changed 142 individual legal actions: FOUR 13, FIVE 107, SIX 22. H493 found **70 premature last-copy burns** (FOUR 11, FIVE 46, SIX 13). Each of those 70 choices played a provably final copy of an uncounted future rank without counting it in that same row; under H494, the resulting position cannot win. These are **individual changed actions**, not 70 distinct games or 70 champion regressions. H492 produced zero rescues and 19 actual regressions; the audit does not establish that all 19 were caused by a premature burn.

Here we test the *reverse* counterintuitive action: in the last selectable row, sometimes play an obsolete rank **instead of** a championship-selected future unique number, preserving that vital last copy for the forced final row. This preserves the certified rank but may sacrifice a productive multi-rank cascade now. The hypothesis is empirical, not a theorem of victory.

## Frozen policies

All arms exactly follow the independently qualified H384/H398/H196 opening until zero-based phase FOUR 6, FIVE 4, SIX 3. At that **single** response row, only if public target is in 4..9, champion proposes a rank **strictly greater** than the current target, and the acting player holds an obsolete card, replace the proposed rank with the **lowest obsolete** rank under:

1. `last_copy`: exactly two previously *publicly played* copies of the proposed future rank (so this is the unique surviving copy).
2. `last_copy_far`: same, but proposed rank is at least two greater than current target.
3. `scarce_copy`: at least one previously publicly played copy (broader and deliberately risky).

Champion is the control. A replacement only uses the acting player's own hand and public attributable plays. All cards are legal and simultaneously chosen; the experiment never queries another hand, teammate intentions or current hidden simultaneous actions. FIVE/SIX finish with their one compulsory last card, without using a stale Bayesian posterior after the intervention. FOUR plays exactly seven full rows and leaves its two extra dealt cards unplayed.

## Original physical development design

Two NEW never-before-used development cohorts of 300 each per player count, four legal arms on each identical physical shuffled deal:

| Players | Block A | Block B |
|---|---:|---:|
| FOUR | 20409240000 | 20409241000 |
| FIVE | 20409250000 | 20409251000 |
| SIX | 20409260000 | 20409261000 |

Use the original thirty-card deck with exactly three copies of every 1..10, strict one-card-per-active-seat rounds and public attributed choices. Independently replay each completed original-deck history; verify pre-intervention prefix identity, winners and literal per-seed flags. Report changed choices, actual rescues/regressions, paired exact two-sided probabilities, block-specific results, uncertainty and failure examples.

Advancement requires **both disjoint 300-game blocks net-positive** vs the champion *and* pooled exact paired two-sided probability below **0.0025**, followed by a distinct independently implemented original-deck replay and then untouched prospective championship holdouts. Do not promote on exploratory or retrospective samples. All three variants are primary, with no three-player optimization and no consumption of the qualified championship holdouts.

The critical skeptical check is whether preservation changes actual decisions at all, and if so whether any baseline wins are destroyed by withholding an otherwise counting future card. The H494 extinction theorem proves only the hazard of a premature burn, not that withholding a future rank is universally optimal.
