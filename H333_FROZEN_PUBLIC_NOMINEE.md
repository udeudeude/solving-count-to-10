# H333 frozen pre-outcome all-count public-history nominee experiment

Frozen December 9, 2026 **before any new H333 seed results**, after independent H332 60000-opening census. This is a hypothesis-guided ORIGINAL-deck rank-ownership study, not a complete game championship challenge. Do not use H332 seeds for training or validation. No untouched game confirmation holdouts.

**Question:** Can a legal public-attributable first-turn observation improve the rank-zero claimant seat nomination over the simple H330 fixed cyclic owner, at FOUR/FIVE/SIX STANDARD player counts? Training may inspect hidden original physical hands from OTHER training deals offline, but in an actual game the elected seat must depend ONLY on precommitted trained table, current needed rank and publicly revealed seat/rank first turn. Every real move by that seat uses own-card availability only; nonnominees may additionally claim only with an all-three-copy private monopoly certificate. This guarantees ≤1 authorized claimant for every physical allocation; no opponent-hand leak or postdeal conversation.

**Policy arms:**
1. Fixed reference: nominee `(current_target-1 + 1)%players`, used by H330.
2. Public rank-target-seat prior: for each `(target,seat)`, learn whether this seat can privately claim given no triple-copy monopoly, shrunk toward 0.35 by 100 pseudo-observations; choose highest estimated posterior, tie cyclic.
3. Public card-aware classifier: add publicly revealed first-round card rank `(target,seat,first_play)`, shrink toward the target-seat rate by 65 pseudo-observations; elect the highest, tie cyclic. Every seat independently computes the SAME election from public information.

Train 20,000 original physical decks separately per count, seeds FOUR 5334000000..5334019999, FIVE5335000000..5335019999, SIX5336000000..5336019999. Original first turn under confirmed FOUR H262, FIVE H216, protected H317 SIX opening, respectively. Evaluate two **completely distinct 10k original physical deal blocks per count**:
FOUR 5435000000 and 5436000000;
FIVE 5436000000 and 5437000000;
SIX 5437000000 and 5438000000.
(The arbitrary numerical overlap of different player counts does not mean overlapping physical deals since seat count and shuffle interpretation differ, but isolate by count in analysis.)

All learnable labels concern phase0 (target unspent, three remain). Individual training label positive iff seat holds ≥1 target AND no seat is a triple-monopoly holder; in triple-monopoly worlds claimant succeeds regardless of public nominee. At evaluation, **never train on validation deck**; use hidden holdings OFFLINE solely to evaluate candidate claimant success, not to choose or play an actual card. All frozen comparisons are paired to the same physical deal and public first row, compare rescues/regressions, exact two-sided paired tests, and each independent 10k block. Require BOTH blocks positive and adjusted p<.005 for any claim of an **opening claimant** improvement. No complete-game victory claim or promotion is possible from this study, even if significant: it would require a new full publicly playable prescription and an original-deck-conditioned posterior and new fullgame paired seeds.

**Wild counterpoint:** A public first-row rank can signal which future card is *absent* as reliably as which is present. A classifier can improve a nomination while making whole-game outcomes worse by altering expendable-card choices and subsequent public information. A rational policy should optimize actual complete-game winning, not this opening selection proxy. Preserve negative arms and all codebooks. Stop when the experiment answers its predeclared narrow question; do not retrofit features on its heldouts.
