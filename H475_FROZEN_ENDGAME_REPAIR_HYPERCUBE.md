# H475 frozen: endgame rescue Hamming distance and public signaling potential

Date: 2026-12-11 Eastern. Original 30-card shuffled STANDARD 4/5/6 only; no THREE optimization, no preexisting or future championship holdout. At start reviewed README, RECURRING_RESEARCH, RESEARCH_LOG, game.py, standard_champions.py, H384/H398/H196 source, H473/H474 mathematics/tests and recent original outcome records.

## Motivation and mathematical object

A two-round public bit certificate is useful only when a **remaining selectable action** can make a losing game win. Prior H473 measured opportunity to transmit, not opportunity to *repair* a champion endgame. This study conditions on the ACTUAL legal qualified champion public prefix and physically remaining cards, then enumerates ALL possible jointly selected penultimate row cards **offline after gameplay**. It does NOT submit all hands to any live agent.

Fixed response phases: FOUR immediately before its seventh/final row (two long hands of size 2, two short hands of size 1, with one unused long-hand card each); FIVE immediately before round five (five two-card hands, then a forced sixth row); SIX immediately before round four (six two-card hands, then forced fifth row). No invented eighth FOUR row.

Each free seat with two DISTINCT ranks contributes one coordinate in a d-dimensional Boolean choice hypercube. Duplicate pairs are forced and contribute zero coordinates. Each vertex is scored by an independently written original singleton-counting evaluator and, for FIVE/SIX, the compulsory final row. For the actual champion row profile b, define W as the winning vertices and d(b,W) as minimum Hamming distance, or infinity if no physical winning continuation. Enumerate 2^d <=64 vertices exhaustively.

**Interpretation**: W nonempty is a perfect-information fixed-prefix rescue bound, not an achievable private/public policy; a losing champion game with distance=1 is *in principle* repairable by changing one actual seat's choice (if the agent could somehow know the correct decision); distance>=2 needs multiple changed seats, but number of transmitted bits is NOT mathematically equal to Hamming distance. This is a code-theory diagnostic, not a theorem about global optimum, since earlier actions may be changed by signal.

## Preregistered experimental design

Two NEW disjoint original 300-game DEVELOPMENT blocks PER n, seeded:
FOUR 20408240000 and 20408241000; FIVE 20408250000 and 20408251000; SIX 20408260000 and 20408261000. Run true H384/H398/H196 champion unmodified on every shuffled deal. Physically replay every observed public sequence independently. Reconstruct private residual cards OFFLINE exclusively AFTER the game; enumerate response profiles, score all terminal continuations, and record (i) champion victories (ii) oracle-fixed-prefix victories (iii) champion losses reparable by exactly one changed seat, by 2+, or impossible (iv) count of winning profiles and dimensions (v) explicit witness seeds/profiles (vi) bytewise per-seed original champion and oracle/one-flip flags. All output includes exact 600 paired outcomes per count. Two blocks separately assessed; no significance tests are needed to assert deterministic per-hand upper bounds. Report empirical prevalence with binomial uncertainty, and do not confuse ceilings with playable performance.

## Skeptical controls and advancement

Tests must include a FOUR legal seven-row original physical example and its untouched two unused cards; duplicate card forced-coordinates; exhaustive disjoint minimal toy domains with independent reference enumeration; impossible and one/multiple flip examples; exact identities: champion winning implies W nonempty and distance0, distance1 rescue implies W nonempty, actual champion profile exists in the enumeration, no result exceeds 2^d. No hidden-hand oracle is ever inserted in player-facing policy decisions.

A playable signaling candidate (separate, later frozen experiment) can advance only on new paired independent 300-game blocks with both positive deltas, exact two-sided discordant probability below 0.0025 and independent physical auditing, before a virgin holdout. H475 itself is observational offline analysis and cannot be champion-promoted.

Wild hypothesis: the key bottleneck for FIVE/SIX may be an **information-hypercube covering radius** rather than signal availability: opportunities to signal could be common while genuinely winning continuations are mostly several simultaneous seat changes away. The contrary hypothesis (many distance-one rescues) would motivate targeted one-bit protocols. The historical seven-day pilot remains assessed by actual qualified wins, not workflow compliance.
