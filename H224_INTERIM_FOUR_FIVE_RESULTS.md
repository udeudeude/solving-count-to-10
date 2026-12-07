# H224 interim exact terminal repair atlas: FOUR and FIVE complete, SIX running

7 December 2026. [Frozen protocol](H224_FROZEN_TERMINAL_REPAIR_PROTOCOL.md), [source](h224_terminal_repair_atlas.py), [independent skeptic and six source jobs](https://github.com/udeudeude/solving-count-to-10/actions/runs/47799051505).

The skeptic **passed all 12 tests** including original one-card engine legality and sharp two-round enumeration witnesses. Both independent 500-game original-deal blocks for FOUR and both for FIVE have also **passed**. SIX's two 500-game jobs were still running at publication of this interim report: no SIX figures inferred.

A two-round *omniscient physical oracle*, which NEVER chooses a live player's card, exhaustively enumerates at most 4/32/64 feasible simultaneous joint first-round rank choices respectively (FOUR/FIVE/SIX), with remaining last-round cards forced. It classifies whether an already dealt, already publicly played position could be won if everyone knew all hands. This is a mathematical upper bound, **not** an achievable distributed win rate.

| 1,000 original games | Confirmed champion actual wins | Omniscient achievable wins with unchanged opening | Salvageable champion losses | H223 changed games | Changed but physically salvageable |
|---|---:|---:|---:|---:|---:|
| **FOUR H220** | **803** | **811** | **8** | **30** | **0** |
| **FIVE H216** | **501** | **629** | **128** | **74** | **2** |
| SIX H196 | pending | pending | pending | pending | pending |

FOUR's eight salvageable champion defeats would each require changing exactly one of the penultimate decisions. Every one of the **30** doomed-card vetoes occurred when perfect coordination was *already* unable to win.

FIVE's **128** physically salvageable champion defeats require:
- **95** cases with at least one seat's penultimate choice changed (minimum **1**);
- **29** cases requiring at least **2** seats to change;
- **3** cases requiring at least **3**;
- **1** case requiring **4** simultaneous corrected choices.

Of the **74** H223 veto-changing FIVE games, **72** were already unwinnable even with perfect coordination. The remaining **two** were theoretically salvageable, but one required **two** simultaneous corrected seats and the other **four**. Thus H223's individual veto could not independently rescue them.

**Independent cohort breakdown:** FOUR 1531400000: 399 champion wins, 3 recoverable losses, 16 changed/0 salvageable; 1532400000: 404, 5, 14/0. FIVE 1531500000: 258, 61, 41/0; 1532500000: 243, 67, 33/2. Representative FIVE multi-seat witness seeds: 1532500163 (salvageable veto changed), 1532500204 (minimum 4-seat rescue), and 1532500014 (minimum 2-seat rescue).

**Implications:** FOUR's lost late-game opportunity is small (0.8 percentage points of these 1,000 games). FIVE has meaningful residual capacity (12.8 points) but much of it is inaccessible without coordinating independent private decisions. H224-A (multi-agent repair barrier) is observed in FIVE, H224-B (all changed H223 games were already impossible) is contradicted by two FIVE cases. Neither result is an algorithmic champion improvement. Future work should distinguish information-theoretic limits from computational local optima, and should consider a whole-team publicly committed codebook, not an isolated single-seat veto.

No THREE tests. No new champion.
