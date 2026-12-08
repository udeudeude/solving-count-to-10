# H280 completed: exact integer feasibility and 960/960 concrete physical winning schedules

**December 8, 2026. Full-information existence certificates, NOT a valid decentralized no-talk strategy and NOT a universal theorem.**

[Frozen pre-outcome H280 experimental specification](H280_FROZEN_EXACT_FEASIBILITY.md) · [exact binary integer formulation and independent real-game replay](h280_exact_omni_milp.py) · [nine successful original/adversarial experimental jobs](https://github.com/udeudeude/solving-count-to-10/actions/runs/48081978194) · [corrected 12/12 independent skeptical tests](https://github.com/udeudeude/solving-count-to-10/actions/runs/48082466836) · [all nine raw cohorts with physical certificate examples](H280_RAW_COHORTS.json).

## Fresh prospective physical evidence

| STANDARD players | Fresh untouched uniform original deals | Preregistered adversarial concentrated decks | Certified physically winnable |
|---|---:|---:|---:|
| FOUR, 8/8/7/7 hands | 200/200 | 120/120 | **320/320** |
| FIVE, five six-card hands | 200/200 | 120/120 | **320/320** |
| SIX, six five-card hands | 200/200 | 120/120 | **320/320** |
| **Total** | **600/600** | **360/360** | **960/960** |

Two 100-deal independent fresh original seed blocks per count: FOUR 1991400000 / 1992400000, FIVE 1991500000 / 1992500000, SIX 1991600000 / 1992600000. Each adversarial count included 60 rotated sorted-rank cluster challenges and 60 greedily concentrated holder allocations; starts FOUR 2000400000, FIVE 2000500000, SIX 2000600000. These 360 constructed stress deals are valid original 30-card physical card partitions, **not samples drawn uniformly from the deck shuffle**.

All nine physical experiment jobs completed successfully, each returned only solver status 0, **no infeasible or time-limit statuses**, and verified every solver-produced winning schedule independently by the unchanged game engine and independent physical trace replay. Nine example schedules (one group of three per count and scenario per cohort, 27 total) and all numerical original cohort outcomes are archived in raw JSON. The earliest H280 original example seed for each count is 1991400000, 1991500000, 1991600000. All cards stay in their original player's hand until played; 4-player unequal hand sizes and inactive final seats preserved.

## Mathematical result: exact finite integer characterization

For each original physical card c and round t, binary x[c,t] selects its actual simultaneous one-card-per-active-player round, with one round per card and one card per active seat per round. For each rank v and round t, binary w[v,t] chooses a uniquely displayed occurrence of v, exactly once over rounds. Integer constraints force exactly one v when w[v,t]=1; cumulative precedence constraints force the designated unique ranks 1..10 to occur in nondecreasing round order. A feasible assignment **if and only if** a whole-game victory is physically schedulable: every actual winning game yields such an assignment; any assignment with ordered singleton ranks necessarily advances the target beyond 10 by the last round. Game.play then provides independent witness verification.

Unlike H279's simulated-annealing **heuristic**, H280's integer program is an exact feasibility formulation rather than a local search objective. A complete solver-reported infeasibility would require additional independent checking before advertising an impossibility theorem, but every H280 case was positive with a fully physically verified winning witness.

## Important scientific distinction

Together with [H279's 480/480 sampled original uniform decks](H279_COMPLETED_RESULTS.md), we now have **1,440 distinct concrete physically winnable dealt arrangements** across FOUR/FIVE/SIX STANDARD: 1,080 uniformly sampled originals and 360 deliberate nonuniform rank clusters. This does **not** establish universal winnability for all possible original deals. The centralized omniscient scheduler sees the other players' private cards **after the game** and is NOT a legal live no-discussion strategy. The established live champions remain FOUR H262, FIVE H216, SIX H196, whose win probabilities are materially below 100%.

The central unsolved question has sharpened from "Is physical scheduling possible?" to "How can players coordinate without seeing anyone else's private hand?" Public attributable earlier plays and predeal protocols are the lawful information channel. A more radical, independently testable mathematical direction is an **identical public timetable for paired consecutive ranks**. A SIX player has only five original cards, so the simple obstruction to placing both triple-copy ranks in the same seat (six cards) cannot arise, unlike FOUR or FIVE. This is suggestive but not a proof that the fixed timetable always works or is playable without information sharing. See the unorthodox hypotheses ledger.

## Verification caveat and correction

The first H280 skeptical CI run failed solely because its *test* compared a set of player counts to a tuple of counts. [Commit af228e2](https://github.com/udeudeude/solving-count-to-10/commit/af228e247d84b3879ecab317e01ec3007ce564cd) corrected those two set-type expectations without changing solver, original seeds, adversarial allocations, or mathematical constraints. The fresh corrected skeptical job passed **12/12 tests**, including engine, H279 replay, and H280 independently physically checked certificates. The **nine originally frozen actual experimental jobs** all passed, with no modification of experimental policy.

**Conclusion:** 960 additional certified physical successes, no infeasible instances, no new live champion. The strongest new research direction is information-theoretic public coordination backed by global schedule certificates, not further optimization of local claimant collision rate. No three-player computation.
