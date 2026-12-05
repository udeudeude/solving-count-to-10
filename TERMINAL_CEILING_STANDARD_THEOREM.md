# Exact terminal coordination ceiling for FIVE and SIX STANDARD

**Status:** mathematical theorem and independently falsifiable full-information
diagnostic. The exhaustive oracle is **not a playable strategy**. Source:
[terminal_ceiling_standard.py](terminal_ceiling_standard.py); independent
original-engine verification: [test_terminal_ceiling_standard.py](test_terminal_ceiling_standard.py).

## Theorem

Consider the standard 30-card game (three copies of each 1..10), with
simultaneous **one** card per active player, public attribution and no
communication after the deal. There are equal initial hands of size
`30/n` for `n=5` or `n=6`. Fix the first `30/n-2` complete rounds of
any deterministic playable team protocol, assuming the target has not
already surpassed 10. Then:

1. Every player retains **exactly two physical cards**. Thus the
   terminal action possibilities are completely enumerated by
   `{0,1}^n`, at most **32 indexed profiles for FIVE** or **64 for SIX**.
   Indistinguishable values in a single hand can make some profiles
   outcome-equivalent but cannot create an unenumerated action.
2. For each such profile, reveal the chosen cards simultaneously, advance
   through consecutive values appearing **exactly once** in this round,
   and reveal the other card of each hand in the final compulsory round.
   The target then exceeds 10 exactly if that terminal profile wins.
3. An omniscient centralized planner able to see all remaining private
   cards can win from the given prefix **if and only if** at least one
   enumerated profile wins. Consequently the corresponding indicator is
   a **pointwise upper bound** on the outcome of every legal decentralized
   strategy that preserves the same opening prefix.
4. The difference between the number of oracle-convertible deals and
   victories of a particular legal continuation, measured on identical
   original physical deals, is the number of late **coordination misses**,
   rather than early **irreversible losses**. This is an exact finite-sample
   classification (not an estimate of globally achievable wins).
5. Conditioned on a fixed physical two-card state, independent uniformly
   random physical-card choices yield victory with probability
   `W / 2^n`, where `W` is the number of winning indexed profiles.
   This is an *exact local benchmark*, not a recommendation.

**Proof.** Each initial hand has `30/n` cards. Subtract exactly
`30/n-2` attributable one-card plays from each hand to obtain two.
There are precisely two choices of labeled physical-card index per
seat, chosen simultaneously, giving `2^n` profiles. In the
penultimate round the game's collision and advancement rule depends
only on the values selected; in the final round each player is forced
to reveal the sole remaining card. Therefore these two steps fully
determine success, and enumeration is both exhaustive and sound.
Every legal continuation fixes one of those indexed profiles, so its
success implies the existence of a winning profile. A uniformly
random independent index at each seat gives equal probability
`2^{-n}` per indexed profile, proving the last claim.

**Crucial limitation:** The oracle receives all remaining hands and
therefore violates the game's private-information constraint. It is
ONLY an outside auditor. It cannot be used as the policy's decision
procedure or reported as a strategy champion. It is also not an upper
bound for teams that alter the first `30/n-2` rounds. The exact
comparison to existing [ConditionedFifth](policy_conditioned_posterior.py)
and [ConditionedSpareSix](conditioned_spare_six.py) is valid because each
keeps its own advanced shield's prefix unchanged. Do not compare
against an incumbent that changes the opening.

## Falsification protocol

The test suite independently reconstructs public attributable plays,
enumerates **every one of the 32/64 profiles**, replays each using
[game.play](game.py) on the original deal, and checks equality with
the mathematical oracle, including exhausted-hand rules. The
prospectively fixed [.github/workflows/terminal-ceiling-standard.yml]
(.github/workflows/terminal-ceiling-standard.yml) runs independent
paired-seed cohorts for FIVE and SIX; its logs retain target-specific
salvageability, number of winning profiles, first physical witnesses,
and exact oracle gaps. Seed ranges must be inspected only **after**
source/tests/protocol are frozen. The independent cohorts estimate
population frequencies; they do not alter the deterministic theorem.

## Unorthodox hypothesis ledger

1. **Winning can be information-limited even with cards sufficient for
   a perfect completion.** Status: proved logically possible by the
   theorem; evaluate prevalence against the strongest current
   count-specific decentralized continuations.
2. **Most losses may already be irrecoverable before the final two
   rounds.** Status: open quantitative hypothesis, tested by the oracle
   on fresh physical cohorts, not inferred from win-rate differences.
3. **The number of winning profiles may be small (coordination
   bottleneck) or large (poor action selection).** Status: test the
   exact profile multiplicities and stratify by current target. These
   suggest radically different next protocols.
4. **A decentralized late strategy might nearly saturate the
   omniscient ceiling despite substantial private uncertainty.**
   Status: open; compare exactly on paired games, not on unrelated
   cohorts.

Unlike a proof of global optimality, this diagnostic helps decide whether
future effort should attack early signaling/shielding or final-round
coordination. FOUR has a distinct 8/8/7/7 geometry and a preexisting
[2x2 oracle](late_four_oracle_gap.py); it is not silently forced into
the equal-hand FIVE/SIX geometry.


## Stronger result: a temporal-cut Boolean satisfiability equivalence

There is an exact alternative to simulating either round. For any terminal
binary action vector, let `A_k` and `B_k` be the number of copies of value
`k` revealed in the penultimate and final round respectively. The
vector is winning **if and only if** there exists an integer cut `c`
between the current target `t` and 11 (inclusive) such that

- for **every** integer `k` with `t <= k < c`, `A_k = 1`;
- for **every** integer `k` with `c <= k <= 10`, `B_k = 1`.

There are no constraints on obsolete values, or on values played in the
wrong round outside their assigned range. This is a disjunction of
`12-t` Boolean exact-one constraint systems, one per candidate cut,
with one binary variable per player's physical pair.

**Proof (both directions):** If the profile wins, set `c` equal to the
target immediately after the first round, or 11 if that round already
wins. Every prior target was advanced exactly once in `A`; every
remaining target was advanced exactly once in `B`, establishing the
conditions. Conversely, a satisfying cut implies that the first round
advances to at least `c`. All integers from `c` through 10 appear
exactly once in the final round, so it advances from that point to
victory. This equivalence also handles duplicates in a private pair:
the two choices may be behaviorally identical, but both physical
binary assignments are represented.

Unlike a generic game-tree search, this transforms the endgame into
a **small exact-one constraint satisfaction problem with a monotone
temporal frontier**. It suggests a new, not-yet-validated distributed
protocol: publicly preselect a temporal cut and let every seat locally
allocate its two private values between the immediate and final
rounds, instead of assigning exclusive numerical owners. Global
satisfiability is not itself public, so one cannot transfer the
omniscient witness into the legal policy. That obstruction is precisely
the research challenge.

[Independent cut constraint engine](terminal_cut_logic_standard.py) and
[tests against the separate advance()-based oracle](test_terminal_cut_logic_standard.py).
