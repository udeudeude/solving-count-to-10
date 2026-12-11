# H475 completed original STANDARD endgame rescue hypercube: 1,800 fresh matched games

**December 11, 2026 Eastern. All SEVEN H475 original-source and skeptical jobs PASS:** [original workflow](https://github.com/udeudeude/solving-count-to-10/actions/runs/48727666052). All six unabridged original 300-game block records, full 300-byte per-seed winner flags for FOUR/FIVE/SIX, 300-byte oracle flags, distance<=1/2 flags, counters and seed witnesses are preserved in [H476_CAPTURED_H475_ORIGINAL_RECORDS.json](H476_CAPTURED_H475_ORIGINAL_RECORDS.json), committed at [c3be1a3](https://github.com/udeudeude/solving-count-to-10/commit/c3be1a3b1fe08fc3e8ea3a2a7a05e6ada20c903c). H475 was frozen **before** inspecting outcomes: [H475 design](H475_FROZEN_ENDGAME_REPAIR_HYPERCUBE.md), [exact mathematical proof](H475_EXACT_RESPONSE_HYPERCUBE_THEOREM.md), [reproducible source](h475_endgame_hamming_census.py), [skeptical exhaustive tests](test_h475_endgame_hamming_census.py).

## Finding: FIVE/SIX have a much larger *information-conditioned* endgame gap than FOUR

Each player count uses TWO genuinely fresh disjoint original 300-deal DEVELOPMENT blocks. The legal H384/H398/H196 champion plays normally from own hand and attributable public history, one card per simultaneous row, and its entire observed game is independently physically replayed. Only AFTER the game ends does the analyst reconstruct everyone else's remaining cards and exhaust all legal joint choice profiles at a fixed response prefix. This is an **unplayable perfect-information upper bound**, not a newly winning protocol.

| Original STANDARD | Actual champion / 600 | Omniscient fixed-prefix upper bound / 600 | Can be rescued by changing <=1 seat / 600 | Can be rescued by changing <=2 seats / 600 | Extra theoretically salvageable losses |
|---|---:|---:|---:|---:|---:|
| FOUR, seven rows | **468** | 473 | 472 | 473 | **5** |
| FIVE, six rows | **316** | 381 | 365 | 377 | **65** |
| SIX, five rows | **127** | 241 | 203 | 236 | **114** |

The fixed-prefix *oracle gap* is FOUR **0.83 percentage points** (5/600, descriptive Wilson interval 0.36–1.94), FIVE **10.83 points** (65/600, 8.59–13.57), SIX **19.00 points** (114/600, 16.06–22.33). These intervals describe variability in deal samples, NOT evidence of any *achievable* strategy improvement. No paired binomial championship test is justified against an omniscient oracle.

## Exact failure decomposition of all 889 original champion losses

| STANDARD | Actual incumbent losses | No winning continuation with current prefix | Minimum one changed seat | Minimum two changed seats | Minimum three changed seats |
|---|---:|---:|---:|---:|---:|
| FOUR | 132 | 127 | 4 | 1 | 0 |
| FIVE | 284 | 219 | 49 | 12 | 4 |
| SIX | 473 | 359 | 76 | 33 | 5 |

Thus **96.2% of FOUR's losses** are already physically irreparable when the last row arrives if the first six rows remain unchanged. FIVE's fraction is **77.1%** and SIX's **75.9%**. At the same time, the ONE-SEAT upper-bound opportunity is notably larger for FIVE (49/600) and SIX (76/600) than for FOUR (4/600). SIX's omniscient bound would increase its 127/600 observed wins to 241/600, almost doubling actual victories, but no player receives the oracle's opponents' hands.

Both separate 300-game blocks of each count passed every physical source check and the skeptical original-deck/four-seven-row/duplicate-card/exhaustive-toy-action tests. Exact counterfactual masks are individually scored with singleton rank counting. The FOUR original 8/8/7/7 hands leave two unplayed cards, not an eighth round. No hidden hand enters a live policy. Qualifying holdouts were not touched.

## The mathematical and strategic interpretation

At the frozen prefix the action hypercube has at most **4 profiles for FOUR**, **32 for FIVE**, and **64 for SIX**, reduced where a two-card hand contains equal ranks. All FIVE/SIX choices after this row are physically forced, so exhaustive search is an *exact theorem-backed upper bound* for any continuation preserving the prefix. A win with Hamming distance one means a unilateral card change can succeed *if the correct seat and alternative can be identified*. It does **not** imply that one public bit can identify the seat among five/six candidates, or that the affected player could know from its own cards which alternative wins.

The unexpected contrast provides a more discriminating research direction than another unconditional current-target injection: **FOUR has little remaining final-row oracle headroom, but FIVE/SIX have considerable unrealized terminal opportunities, mostly reachable by modifying one or two seats.** That is consistent with hidden-information / implicit coordination being the bottleneck, not proof of the cause. Conversely, most losses are impossible to rescue *after* the chosen response prefix: early play and card preservation remain fundamental.

## Verification and next falsifiable step

The independent [H476 auditor](h476_independent_endgame_hamming_audit.py) uses its own dealer, physical transcript and exact enumerator; its separate [full six-block byte-for-byte original, skeptical/tamper workflow](https://github.com/udeudeude/solving-count-to-10/actions/workflows/h476-independent-endgame-hamming-audit.yml) has been submitted. **Until all seven H476 jobs have actually passed, the H475 conclusions have full primary physical source verification but not a completed independent mirrored archive audit.** Any discrepancy must be investigated rather than attributed to sampling.

Next measure the overlap of one-seat-rescuable fixed-prefix deals and *earlier legally certifiable* public bit channels on those SAME original deals, including who could send, who could receive, and the cost of sending. Then freeze truly playable posterior-conditioned variants and run new separate 2x300 paired original games with independent skeptical mirrors, dual-block gains and exact paired advancement gate before touching untouched holdouts. An earlier signal changes the prefix itself, so the present fixed-prefix upper bound does NOT limit protocols that change earlier cards. Further THREE optimization remains secondary only.

**Qualified champions stay FOUR H384 / FIVE H398 / SIX H196.** No new playable victory gain, no championship promotion, and no change to the historical December 2–8 seven-day pilot outcome assessment.
