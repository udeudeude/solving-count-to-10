# H268 exact target-mutex theorem and independent exhaustive check

Date 2026-12-08. This result applies to H265/H267/H268 type of exclusive one-round target-rank election, at FIVE/SIX STANDARD's third-last round, *given exactly one of three copies of the current target has previously been publicly spent*.

**Theorem (conditional):** Suppose each active seat holds exactly three cards at the election round, precisely two target-rank cards remain, and each seat must play one card simultaneously. Let `o` be any public seat nominee, computed without opponents' private cards. Precommit to the following actions: if `o` has target it plays target; every other player that would otherwise play target selects a non-target alternative; all others keep their intended card. Then the number of target-rank cards played is exactly **one if nominee holds target, and zero otherwise**. This is a biconditional on immediate target counting, **not a theorem of eventual victory**.

**Proof:** If the nominee holds target, it plays one. The other target holder (possibly the nominee itself) cannot play a second target: for every non-nominated hand of length three, at most two target cards survive globally, so that hand necessarily contains at least one other rank. Each nonowner whose intended move is target can therefore defer. If the nominee lacks target, every target holder is a nonowner with that same alternative, so zero target cards play. The number of target plays is therefore the nominee's target-presence indicator. Note that immediate target absence may forfeit progress, and choosing the alternative may spend a strategically essential higher rank.

**Independent executable auditor:** [h268_independent_mutex_checker.py](h268_independent_mutex_checker.py) does **not import H268 or any research engine implementation**. It exhausts all elected seats, all allocations of two surviving target copies (both together or distinct holders), and **all three possible baseline card intentions at every seat**. The remaining ranks may be represented by 2, 3, and 4 because the property depends only on target versus non-target presence. The representative target is 9; relabeling covers other target ranks. This is an exhaustive check of the theorem's local one-round shape, not an enumeration of reachable complete deck histories.

Verification executed locally 2026-12-08:
- FIVE: **18,225 combinations**, zero violations.
- SIX: **91,854 combinations**, zero violations.
- Combined **110,079 combinations**, zero violations.

**FOUR is different:** After five rounds the remaining private lengths can be 3,3,2,2. A nonowner short seat can possess only `[target,target]`. With nominee empty, that player is forced to play target, and thus the stronger biconditional fails. The checker independently constructs that concrete counterexample. The weaker conditional implication "if nominee holds target, unique play" still applies when exactly two target copies survive.

The physical theorem supports the mechanics of [H268](H268_FROZEN_LEAST_EXPOSED_SIX.md); it does **not** establish that H268 beats the SIX H196 champion. Independent untouched paired whole-game holdouts remain the only promotion standard.
