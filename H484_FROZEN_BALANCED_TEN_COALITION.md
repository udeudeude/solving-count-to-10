# H484 frozen balanced-half rank-ten coalition, original 4/5/6 STANDARD

Frozen on December 11, 2026, before any H484 300-game original comparison outcomes were inspected. H483's independent H481 auditor has now finished **7/7 passing** ([verified workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/48745602092)). This is a NEW contender, not a reinterpretation of H481's already observed original outcomes.

## Unexpected hypothesis

The H482 no-message pilot avoids broadcasting a private ten, but selecting **only one** potential early responder is poorly matched to five- and six-person teams. Instead designate a publicly known, fixed, nearly balanced set of eager seats in advance. On the penultimate target-10 row, each eager player plays a 10 if in *their own hand*; the others play their lowest card. No person knows another hand, and no after-deal conversation is needed. All earlier rounds use the actual qualified champion. The response row is simultaneous. The last FIVE/SIX row is physically compulsory (one card per seat), not a call to the incompatible old-opening champion posterior. For FOUR, test the same change only on the **seventh and final** full row as an exploratory negative control; there is no eighth row.

The eager set is seats `0,...,floor(n/2)-1`, fixed before dealing. H484 compares true champion H384/H398/H196, previously studied fixed `{0}` PILOT, and new BALANCED. All use identical champion openings; H484 does not consume championship holdouts.

## Exact finite-state theorem (FIVE and SIX ONLY)

At penultimate target 10 each player has exactly two cards; there is one compulsory final row. Let `c_i ∈ {0,1,2}` be seat i's remaining tens and `sum(c_i) ≤3`. A double-ten holder must play a ten on the response regardless of coalition membership. For holders of one ten, the choice of eager subset determines whether it is played now or forced next row.

- With **exactly one** surviving ten, every eager subset wins either now or next row.
- With any **double-ten** holder, every eager subset wins (one ten uniquely now, or a two-ten collision followed by exactly one surviving compulsory ten).
- With two or three **distinct single-ten** holders and no double-ten holder, a win occurs if and only if the holders are split across eager and non-eager seats: either exactly one ten is played now or the collision leaves exactly one ten for the last row. All eager or all non-eager loses.
- With zero tens, no subset can win.

Therefore BALANCED weakly dominates everyone-plays-minimum in this two-row abstraction, but **neither BALANCED nor one-seat PILOT pointwise dominates the other**. Example: two singletons in seats 0 and 1: PILOT wins; BALANCED (which includes both seats) loses.

For a uniformly distributed size-s subset of distinct singleton-ten owners, where s=2 or 3, an eager group of k out of n seats has success probability

`1 - (C(k,s) + C(n-k,s))/C(n,s)`.

This is maximized by a nearly balanced partition, for both s=2 and s=3. These are conditional ownership-class probabilities, NOT champion-conditioned victory probabilities and NOT full original-shuffle odds.

Exhaustive **UNWEIGHTED allocation classes** with `1≤sum(c_i)≤3`, separately checked by a literal two-round physical scorer:

| Count | Total classes | Everyone minimum | PILOT | BALANCED | BALANCED-only versus PILOT | PILOT-only versus BALANCED |
|---|---:|---:|---:|---:|---:|---:|
| FIVE | 50 | 30 | 40 | **45** | 6 | 1 |
| SIX | 77 | 42 | 57 | **69** | 15 | 3 |

For split singleton owners, PILOT vs BALANCED theoretical conditional win percentages: FIVE (two holders 40% vs60%; three 60% vs90%), SIX (two 33.33% vs60%; three 50% vs90%). The allocations are NOT equiprobable conditional on reaching target10 under the champion's earlier policy. The **FOUR** 8/8/7/7 seven-row terminal geometry lacks the two-row guarantee; no abstract equivalence is asserted there.

## Prespecified original physical experiment

Six never-before-used original development seed blocks, two disjoint 300-deal blocks per count:

- FOUR: `20408840000`, `20408841000`.
- FIVE: `20408850000`, `20408851000`.
- SIX: `20408860000`, `20408861000`.

Run each on the physical original shuffled 30-card deck with three copies of each 1–10, publicly attributable simultaneous one-card moves, FOUR exactly seven full rows, FIVE six, SIX five. Include independent original-physical complete replay, full per-game winner bytes, paired rescue/regression counts, exact paired discordant probability, and postgame mechanism counts. No hidden-hand details are read by live players.

BALANCED is eligible for further confirmation only if it strictly beats the qualified champion **in both independent 300-game cohorts** of a given variant **and** pooled exact two-sided paired probability is below `.0025`, then passes a separately frozen *new* virgin holdout. A mathematical improvement versus a uniformly weighted abstract distribution does not count as a playable champion gain. PILOT is a previously rejected structural comparator, not a promotion candidate.

Next independently reimplement replay from source and audit any observed winners and failures; diagnose split singleton ownership and public target-ten frequency. Log negative findings honestly; preserve H384/H398/H196 champion and historical December 2–8 seven-day pilot accounting.
