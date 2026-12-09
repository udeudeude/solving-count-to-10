# H303: exact final-two-round physical-feasibility decision theorem

## Scope and precise statement

In the original 30-card one-card-per-active-player STANDARD game, let a fully played public prefix leave at most **two physical cards per seat** and current required rank `t`. Let each residual seat multiset be `H_i`, and let `R_v` denote the total remaining multiplicity of rank `v`. For any choice vector `a = (a_i in H_i)` containing one card for every nonempty residual seat, define first-round multiplicities `A_v = number of selected a_i equal to v`. Define the final residual multiplicities `B_v = R_v - A_v`. Let `F(t,C)` repeatedly increment from `t` precisely while `C_t = 1`.

**THEOREM.** A physically legal continuation counts to ten before exhausting these residual cards **if and only if** there exists a legal choice vector `a` for which

```
F(F(t, A), B) > 10.
```

If the first F already exceeds ten, the game ends immediately, and B need not be played. If no cards remain after the first turn, B is empty. All remaining cards are mandatory in the following turn; the game therefore has no additional decisions.

### Exhaustive decision complexity

For each nonempty `H_i`, there are exactly `|set(H_i)|` legal choices. The exact decision procedure enumerates their Cartesian product, with **at most** `2^m` alternatives when `m` seats have two cards. The standard game's final two active rounds have:

| STANDARD players | Public prefix | Residual hand lengths | Maximum alternatives |
|---|---:|---|---:|
| FOUR | six rounds | (2,2,1,1) | 4 |
| FIVE | four rounds | (2,2,2,2,2) | 32 |
| SIX | three rounds | (2,2,2,2,2,2) | 64 |

The theorem includes the original uneven FOUR hand sizes exactly. Duplicate-value private pairs make the alternative count smaller.

## Proof

All players with a nonempty residual hand must choose exactly one present value in the penultimate turn by the STANDARD rules. Therefore every legal next turn is one of the enumerated choice vectors, and each such vector defines first-turn counts A. The original game advances across consecutive uniquely represented ranks, exactly F(t,A). Removing the chosen cards leaves R-A; each nonempty hand now holds at most one card, so there is no strategic choice in the second turn, whose counts are B. The second advance is exactly F(F(t,A),B). Thus every game-winning physical continuation appears in the enumeration; conversely every enumerated winning vector is physically playable. This establishes both directions and the exhaustive bound.

## Crucial epistemic distinction

This theorem gives an **omniscient hindsight oracle**. It inspects the actual remaining private hands, which no legal live player can inspect, and is **not an implementable no-communication cooperative policy**. The executable research instrument [h303_terminal_oracle_gap.py](h303_terminal_oracle_gap.py) calls this theorem only after separately executing whole legal policies through original game.play. The [independent skeptic](test_h303_terminal_oracle_gap.py) uses a second round-counting implementation, exhaustively tests each vector, checks FOUR imbalance, and replays winning witnesses through original physical replay.

H303's six frozen matched source cohorts compare oracle-feasibility with genuine H262, H216, H196 and (for FIVE) H295 and H302, to distinguish early irreversible physical failures from feasible late opportunities missed under private information. See [preregistered protocol](H303_FROZEN_ORACLE_GAP_PROTOCOL.md) and [source-verification Action](https://github.com/udeudeude/solving-count-to-10/actions/runs/48195608562).

It is mathematically possible that a physically winning continuation exists but is inaccessible to any player who has only their own cards and public attributable history; the theorem does not collapse that gap.
