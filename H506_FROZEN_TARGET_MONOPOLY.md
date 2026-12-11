# H506 FROZEN before original outcomes: target-monopoly timing

December 11, 2026. This experiment studies the **FOUR/FIVE/SIX one-card standard variants only**. It directly follows the H503 null result, but asks a different question from last-copy self-blocking: does **forcing current progress** when a seat privately owns all surviving copies of the *current* target improve complete games?

## Mathematical statement (exact)

Fix a legal public history and current target t. A player holding m >= 1 copies of t, and observing p earlier attributed public copies, knows **nobody else possesses t** if and only if p + m = 3. This uses the original physical deck's exactly three copies per rank. If the player instead plays a card v different from t, no one can count t in this simultaneous row; the count stalls. If that player plays t, it is a singleton in the simultaneous row regardless of how many other copies remain inside *their own hand*, so the count advances at least to t+1. This is **strict one-row progress dominance** with the other simultaneous choices held fixed.

This does **not** prove whole-game nonregression: changing the timing may sacrifice v or obstruct a later multi-rank sequence. The paradox to test is whether a privately certified, collision-free current target should be deliberately withheld for later.

## Precommitted legal arms

- `champion`: qualified frozen FOUR H384, FIVE H398, SIX H196.
- `terminal_obsolete`: intervene only on the last selectable row (FOUR row7; FIVE row5; SIX row4), and only if champion would spend an obsolete card.
- `terminal_any`: same last selectable timing, but also override champion future-card proposals.
- `all_obsolete`: intervene at any round if champion would spend an obsolete card.
- `all_any`: intervene at any round regardless of proposed rank, subject to monopoly proof.

In all modes, an intervention replaces only the acting seat's one card with its privately held current target. Each seat's own intervention memory leads that seat to use the preagreed `lowest_useful` fallback in later rounds. Other seats continue champion until their own histories render its original-conditioned posterior locally undefined, when they too use the same public/own-hand fallback. Do not interpret a newly altered history using the original champion's posterior as though it were guaranteed coherent. This is an explicit limitation of the proposed playable protocol and part of the empirical experiment.

Use new 2x300 original 30-card paired-seed blocks PER COUNT: FOUR 20409640000 and 20409641000; FIVE 20409650000 and 20409651000; SIX 20409660000 and 20409661000. All policies receive only own cards, public target, publicly attributed previous plays, seat ID and random generator; no opponent unplayed hand, after-deal discussion, external bit or hand disclosure. Verify seven FOUR rounds (8/8/7/7, two unplayed), six FIVE rounds, five SIX rounds, and every actual complete result with independent physical replay. Preserve full binary winning flags, unilateral changes by owned rank multiplicity, paired rescue/regression counts, first legal witness and fallback counts.

**Advancement gate:** both separate 300-game blocks strictly net-positive against each count-specific champion, aggregate exact paired two-sided p < 0.0025; next independently implemented replay/tamper verification, then and only then untouched championship holdouts. A progress theorem is not a victory claim. No 3-player optimization. Maintain unorthodox hypotheses ledger and seven-day pilot verdict based on qualified actual game outcomes.

Predictions under test: (1) monopoly current-rank actions arise more often than H503 certified FUTURE-last-copy self-blockage; (2) `all_obsolete` may be less harmful than `all_any` despite less immediate progress; (3) FIVE target4–7 and SIX target5–7 contain most actionable endgame opportunities, while FOUR's late headroom remains smaller. These are **hypotheses**, not established results.
