# H238: pointwise-safe obsolete-target exchange, independent cut audit

**7 December 2026.** This is a mathematical and controlled local-enumeration report, NOT a completed GitHub Actions experiment and NOT a new champion announcement.

## Formal guarantee

See [H238 certified theorem](H238_CERTIFIED_OBSOLETE_TARGET_EXCHANGE.md). Suppose in the penultimate round a player holds the unique unplayed copy of the current target `t` and exactly one obsolete card `o<t`, and would otherwise play `o`. Swapping the timing of these two cards cannot turn a real physical win into a loss, for *any* other active players' choices. Crucially the next round is compulsory, and original-deal Bayesian inference about every earlier public round remains unchanged.

The statement is **sharp**: when the displaced card is useful rather than obsolete, earlier target play can turn a physical win into a loss (the explicit FOUR target-nine / duplicated final-ten example is in the proof document). Thus generalizing this safety condition without proof is not justified.

## Independent original-deck cut exhaustive-other-choice audit

A **separate**, source-game-independent Python evaluator was executed locally before looking at any H237/H238 prospective cohort outcome. It reproduces the original 30-card deal, deliberately constructs each random player's last-two-card residual from physical hands, then fixes a candidate actor whose last needed `t` is uniquely held and whose alternative `o<t` is obsolete. For every such residual it enumerates **EVERY** simultaneous penultimate card choice of the other active actors, independently advances the count, and checks exact compulsory final plays. `t` was set to the maximum of the two actor cards as an artificial local problem; this does **NOT** represent the target distribution of real champion games.

**Reproduce:** `python -u h238_independent_cut_audit.py --sample 15000`, with deterministic independent random seed `173000000 + players` for each count. The script imports no project simulator or strategy.

| STANDARD players | Qualifying physical cut states | Independently enumerated joint-choice cases | Counterexamples to no-regression | Strict rescue choice cases |
|---|---:|---:|---:|---:|
| FOUR | 20,409 | 39,260 | **0** | 2,554 |
| FIVE | 35,148 | 480,888 | **0** | 42,028 |
| SIX | 34,067 | 896,874 | **0** | 91,375 |
| **Total** | **89,624** | **1,417,022** | **0** | **135,957** |

These are *conditional artificial cut choices*, not observed original-game win events; do NOT divide the number of strict rescues by the number of cases to estimate game-winning percentage. The strength of this evidence is an independent attempt to falsify a theorem, not efficacy.

## Original-game proof-vs-usefulness trial

A separate [private executable certified policy](h238_certified_obsolete_target.py) and [source and theorem skeptics](test_h238_certified_obsolete_target.py) were committed with a [six-cohort original-game workflow](.github/workflows/h238-certified-obsolete-target.yml): two independent 600-game blocks FOUR, two 600-game blocks FIVE, two 400-game blocks SIX, all genuinely paired against current H220/H216/H196 champions with original 30-card deals and one card per active seat. Tests check original-deck multiplicities, public attribution, unequal FOUR seat schedule, exact changed action certificate and independent replay.

**Status when report committed:** GitHub Actions outcomes unverified; no actual rescue/regression counts available. The cohort script itself refuses a regression and prints actual win counts, seeded witnesses, and matched exact probability. Precommitted holdout-before-promotion requirement still applies. [H237](H237_FROZEN_TERMINAL_PREDECESSOR_PROTOCOL.md) separately tests broader, *not* guaranteed-safe variants, on different seed blocks.

## Handoff

Look up the latest H237/H238 workflow runs and per-cohort logs. If H238 fails a test, distinguish a **real theorem counterexample** from a programming or artificial-witness defect; preserve both error and corrected tests. If H238 has zero actual rescues despite the 135,957 local counterfactual rescue cases, reject the temptation to call that a contradiction: local artificial target selection differs radically from the champions' conditional distribution of real target and residual cards. Distinguish empirical usefulness from mathematical soundness.
