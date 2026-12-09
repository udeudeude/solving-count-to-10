"""Final-round reservation and two-round omniscient diagnostic.

Standard one-card modes only. A prearranged final-round ownership pattern
determines what to *save* when two cards remain, reversing the usual
pick-what-you-own-now heuristic. No player sees another player's hidden cards.

Research cohorts (Python random.Random deal algorithm):
  six-player validation  61000000..61019999
  six-player replication 62000000..62019999
  four/five exploratory  63000000..63004999
  conditional oracle diagnostic 64000000..64002999
Run: python -u final_round_reservation.py
"""
from collections import Counter
from dataclasses import dataclass
from itertools import product
from math import ceil, sqrt
from random import Random
from game import deal, play
from multiplayer_results import coordinated, NUMBER_OF_PLAYERS
from free_absence import FreeAbsence
from public_inference import PublicInference


@dataclass(frozen=True)
class ReserveFinalOwner:
    """Save the final-round assigned card when exactly two remain.

    This is strictly a pre-agreed individual choice based on the player's
    own hand and public state. It never inspects another player's cards.
    """
    players: int
    baseline: object
    guard_target_at_most: int = 0
    reverse: bool = False

    def __call__(self, hand, target, history, player, rng):
        normal = self.baseline(hand, target, history, player, rng)
        last_round = ceil(30 / self.players) - 1
        if len(history) != last_round - 1 or len(hand) != 2:
            return normal
        a, b = hand
        if a == b:
            return normal
        if (self.guard_target_at_most and target <= self.guard_target_at_most
                and normal == target):
            return normal
        a_owns = (a - 1 + last_round) % self.players == player
        b_owns = (b - 1 + last_round) % self.players == player
        if a_owns == b_owns:
            return normal
        # Save an owned final-round card: play the other now.
        if not self.reverse:
            return b if a_owns else a
        return a if a_owns else b


def champion(players):
    if players == 4:
        return FreeAbsence(4, 1, "all")
    if players == 5:
        return PublicInference(5, "cycle", "owner_certificate", 3)
    if players == 6:
        NUMBER_OF_PLAYERS[0] = 6
        return coordinated(horizon=3, certificate_first=True)
    raise ValueError(players)


def paired(x, y):
    assert len(x) == len(y) > 1
    n = len(x)
    rescued = sum(bool(a) and not bool(b) for a, b in zip(x, y))
    regressed = sum(bool(b) and not bool(a) for a, b in zip(x, y))
    delta = (rescued - regressed) / n
    variance = ((rescued + regressed) / n - delta * delta) * n / (n - 1)
    return rescued, regressed, delta, 1.96 * sqrt(max(0.0, variance) / n)


def cohort(players, start, count, strategies, audit=False):
    NUMBER_OF_PLAYERS[0] = players
    outcomes = {name: bytearray(count) for name in strategies}
    for i in range(count):
        seed = start + i
        hands = deal(players, Random(seed))
        for name, policy in strategies.items():
            if audit and i < 50:
                won, trace = play(hands, policy, Random(seed + 10000000),
                                  cards_per_turn=1, trace=True)
                independent_replay(hands, trace)
                assert won == (trace[-1][2] == 11)
            else:
                won = play(hands, policy, Random(seed + 10000000),
                           cards_per_turn=1)
            outcomes[name][i] = won
    return outcomes


def independent_replay(hands, history):
    """Use original hands only in an auditor, not within playable policy."""
    remaining = [list(hand) for hand in hands]
    if len(remaining) == 4:
        # Independent auditor must reject the historical invalid 2-seat eighth.
        assert len(history) <= 7, "FOUR STANDARD ends after seven full rounds"
        assert all(tuple(p for p, _ in moves) == (0, 1, 2, 3)
                   for _, moves, _ in history), "FOUR requires all four seats"
    target = 1
    for before, moves, after in history:
        assert before == target
        assert len(moves) == len({p for p, v in moves})
        assert set(p for p, _ in moves) == {p for p, h in enumerate(remaining) if h}
        counts = Counter(v for _, v in moves)
        for p, v in moves:
            assert v in remaining[p]
            remaining[p].remove(v)
        while target <= 10 and counts[target] == 1:
            target += 1
        assert after == target
    return target


def advance(target, cards):
    counts = Counter(cards)
    while target <= 10 and counts[target] == 1:
        target += 1
    return target


def omniscient_two_round_possible(hands, target):
    """An intentionally UNPLAYABLE centralized upper-bound diagnostic.

    Exact for six players, each with two remaining cards and two rounds.
    All 2**6 first-round combinations are checked; last round is forced.
    Never call this inside a playable policy.
    """
    assert len(hands) == 6 and all(len(h) == 2 for h in hands)
    for bits in product((0, 1), repeat=6):
        chosen = [hands[p][bits[p]] for p in range(6)]
        next_target = advance(target, chosen)
        last = [hands[p][1-bits[p]] for p in range(6)]
        if next_target > 10 or advance(next_target, last) > 10:
            return True
    return False


def analyze_two_round_ceiling(start=64000000, count=3000):
    """Compare incumbent with centralized salvage AFTER identical first 3 rounds."""
    policy = champion(6)
    early = incumbent = oracle = 0
    res_x = Counter()
    for seed in range(start, start + count):
        hands = deal(6, Random(seed))
        # Run full engine, then reconstruct exactly the initial 3 public rounds.
        won, hist = play(hands, policy, Random(seed + 10000000),
                         trace=True, cards_per_turn=1)
        independent_replay(hands, hist)
        if won:
            incumbent += 1
        if len(hist) <= 3:
            # A win by round 3 is automatically available to the oracle.
            assert won
            early += 1
            oracle += 1
            continue
        state = [list(h) for h in hands]
        target = 1
        for before, choices, after in hist[:3]:
            assert before == target
            for p, v in choices:
                state[p].remove(v)
            target = after
        assert all(len(h) == 2 for h in state)
        possible = omniscient_two_round_possible(state, target)
        if possible:
            oracle += 1
            if not won:
                res_x[target] += 1
        assert not won or possible, "centralized oracle must subsume incumbent"
    print("TWO-ROUND OMNISCIENT CEILING", "seeds", start, start + count-1,
          "deals", count, "early wins", early,
          "incumbent wins", incumbent, "oracle wins", oracle,
          "recoverable incumbent losses", oracle-incumbent,
          "recoverable_by_target", dict(sorted(res_x.items())), flush=True)
    return incumbent, oracle


def report(players, stage, start, data):
    base = data["old"]
    print("PLAYERS", players, "STAGE", stage, "SEEDS", start,
          start+len(base)-1, "DEALS", len(base), flush=True)
    for name, obs in data.items():
        rescued, regressed, delta, half = paired(obs, base)
        print(" ", name, sum(obs), "/", len(obs),
              f"{sum(obs)/len(obs):.5%}", "paired_delta_pp",
              f"{100*delta:+.3f}", "95%_half_width_pp", f"{100*half:.3f}",
              "rescued", rescued, "regressed", regressed, flush=True)


def run():
    for players in (6, 5, 4):
        base = champion(players)
        policies = {
            "old": base,
            "reserve_final": ReserveFinalOwner(players, base),
            "reserve_guard_6": ReserveFinalOwner(players, base, 6),
            "reserve_guard_8": ReserveFinalOwner(players, base, 8),
            "dump_final_owner": ReserveFinalOwner(players, base, reverse=True),
        }
        cohorts = ((61000000, 20000, "independent validation"),
                   (62000000, 20000, "skeptical replication")) if players == 6 else (
                   (63000000, 5000, "exploratory transfer"),)
        for start, count, label in cohorts:
            obs = cohort(players, start, count, policies, audit=True)
            report(players, label, start, obs)
            for name in policies:
                if name == "old":
                    continue
                for i, (a, b) in enumerate(zip(obs[name], obs["old"])):
                    if not a and b:
                        print("  REGRESSION", name, "seed", start+i, flush=True)
                        break
    analyze_two_round_ceiling()
    print("COMPLETE: tests of legal public-only strategies and centralized diagnostic.", flush=True)


if __name__ == "__main__":
    run()
