# H223 frozen FOUR/FIVE/SIX provably nonregressing terminal veto experiment

7 December 2026, written **before** running the new six complete-game cohorts.

## Mathematics already checked

[Theorem and proof](H223_CERTIFIED_DOOMED_PLAY_THEOREM.md) plus [independently run standalone auditor](h223_exact_veto_audit.py): under simultaneous one-card play, spending the last copy of a future number `y` when the group cannot possibly count all ranks from the current target through `y` in this very round is certain defeat. A public capacity gap or private monopoly over a predecessor rank gives a locally verifiable certificate. Exhausted 23,760 capacity cases and 204,930 private-monopoly cases, with 18 sharp boundary witnesses and **zero counterexamples**. This proof is stronger than a statistical result.

**Pointwise dominance corollary:** Wrap a frozen champion's final-two-round first move; leave its full early opening and its original Bayesian terminal plan untouched except when the chosen card is provably doomed and a private alternate exists. At the first divergence, the unwrapped game has already committed an irreversible defeat, so the wrapper can never destroy an otherwise successful game. If even a single originally valid physical seed regresses, the code/tests are broken.

## Predeclared comparisons

Two independent 500-deal **original physical** blocks for each primary count, 3,000 paired deals total:

| Count | Development A seed range | Development B seed range | Frozen old policy |
|---|---|---|---|
| FOUR | 1531400000..1531400499 | 1532400000..1532400499 | H220 |
| FIVE | 1531500000..1531500499 | 1532500000..1532500499 | H216 |
| SIX | 1531600000..1531600499 | 1532600000..1532600499 | H196 |

Use `h223_certified_veto_standard.py`, `cards_per_turn=1`, actual original unequal FOUR 8/8/7/7 and equal FIVE/SIX hands. Independently replay each full trace. Report actual complete-game wins, number and kind of veto certificates, number of actual deviations, rescue seeds, regressions (expected exactly zero by proof), paired p for observation only. No hidden opposing cards supplied to decisions. The prior openings and original-physical Bayesian posterior remain exactly those of their respective frozen champions.

This is DEVELOPMENT of measured rescue frequency. Mathematical weak dominance is already proved for the code's intended semantics; any observed nonzero rescue plus independently verified source replay would demonstrate strict pointwise improvement on at least one positive-probability physical deal. **Do not automatically promote** to the champion registry without positive verified results and a separate independent original-game audit. If zero rescues, record an informative negative: strong optimized endgames may already avoid provably doomed terminal actions.

## Unorthodox hypotheses ledger

- H223-A: A mathematically compulsory veto yields rescues even against highly optimized champions: UNTESTED.
- H223-B: The FOUR/FIVE/SIX champions already avoid every certified-doomed last-copy move: UNTESTED and falsifiable by logging actual veto changes.
- H223-C: More aggressive H219 resource protection sometimes damages wins because it acts before the current round's capacity limits are checked: mathematically plausible, not established as the causal explanation of specific observed regressions.
- H223-D: A proof-based dominance upgrade may require smaller samples than ordinary strategy comparison; proof establishes nonnegative gain, but sample estimates of gain still need independent holdouts.

Theoretical certificate and independently run finite audit are complete; original-game complete-victory comparison awaits CI. This is 100% FOUR/FIVE/SIX primary work. Three-player two-card play is not included.
