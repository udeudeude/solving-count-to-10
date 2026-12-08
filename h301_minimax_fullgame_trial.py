"""H301: frozen original-game H300 lottery vs H299 fixed opening experiment.

Original STANDARD FOUR/FIVE/SIX; first-round H300 is followed by IDENTICAL
non-Bayesian rotating-owner / private-monopoly continuation for both arms.
No champion posterior is borrowed after a changed opening. Champions are
independent intact benchmarks, not continuation controls.
No postdeal communication or opponent-hand inspection in live policies.
"""
import argparse
import json
from collections import Counter
from dataclasses import dataclass
from math import comb
from random import Random

from h300_minimax_opening import SIZES, K, choose_first_move
from game import deal, play
from standard_champions import champion_standard
from final_round_reservation import independent_replay

STARTS = {4: (2301300400, 2302300400),
          5: (2301300500, 2302300500),
          6: (2301300600, 2302300600)}
GAMES = 500


def exact_paired_p(rescues, regressions):
    n = rescues + regressions
    if n == 0:
        return 1.0
    return min(1.0, 2 * sum(comb(n, k)
               for k in range(min(rescues, regressions) + 1)) / 2**n)


@dataclass(frozen=True)
class H301NoPosteriorContinuation:
    players: int
    opening_roles: tuple

    def __post_init__(self):
        if self.players not in SIZES:
            raise ValueError("only FOUR/FIVE/SIX original STANDARD")
        if any(not 0 <= seat < self.players for seat in self.opening_roles):
            raise ValueError("bad public predeal roles")

    def __call__(self, hand, target, history, seat, rng):
        if not history:
            return choose_first_move(hand, seat, self.opening_roles)
        spent = sum(v == target for _, moves, _ in history for _, v in moves)
        left = 3 - spent
        copies = hand.count(target)
        if copies and (left == 1 or copies == left):
            return target  # Public last-copy or private full-monopoly certificate.
        active = tuple(i for i, size in enumerate(SIZES[self.players])
                       if size > len(history))
        if not active:
            raise AssertionError("Called when all players inactive")
        stalls = 0
        for before, _, after in reversed(history):
            if before == target == after:
                stalls += 1
            else:
                break
        elected = active[(target - 1 + stalls) % len(active)]
        if copies and seat == elected:
            return target
        alternatives = [v for v in hand if v != target]
        if not alternatives:
            return target  # Forced one-card hand.
        obsolete = [v for v in alternatives if v < target]
        if obsolete:
            return max(obsolete)
        duplicates = [v for v in alternatives if hand.count(v) >= 2]
        return max(duplicates) if duplicates else max(alternatives)


def lottery_roles(players, seed):
    # Separate preregistered public pseudorandom stream, never from hands.
    return tuple(sorted(Random(seed + 3300300000).sample(range(players), K[players])))


def cohort(players, start, games=GAMES, audit=GAMES):
    if players not in STARTS or start not in STARTS[players]:
        raise ValueError("unregistered H301 cohort")
    if not 2 <= games <= GAMES or not 0 <= audit <= games:
        raise ValueError("invalid H301 size/audit")
    counts = Counter()
    examples = {}
    for i in range(games):
        seed = start + i
        public_roles = lottery_roles(players, seed)  # predeal public roles
        hands = deal(players, Random(seed))
        if tuple(map(len, hands)) != SIZES[players]:
            raise AssertionError("Original hand sizes altered")
        policies = {"fixed": H301NoPosteriorContinuation(players, (0,)),
                    "lottery": H301NoPosteriorContinuation(players, public_roles),
                    "champion": champion_standard(players)}
        traces, wins = {}, {}
        for name, policy in policies.items():
            won, trace = play(hands, policy, Random(seed + 10000000),
                              cards_per_turn=1, trace=True)
            wins[name] = won
            traces[name] = trace
            counts[name + "_wins"] += int(won)
            n1 = sum(v == 1 for _, v in trace[0][1])
            counts[name + "_first_unique1"] += int(n1 == 1)
            counts[name + "_first_collision1"] += int(n1 >= 2)
            if i < audit:
                assert (independent_replay(hands, trace) > 10) == won
                for round_i, (_, moves, _) in enumerate(trace):
                    assert tuple(s for s, _ in moves) == tuple(
                        s for s, h in enumerate(hands) if len(h) > round_i)
        # These two arms have the SAME continuation function of their OWN
        # private hand and the actually observable public history.
        for base in ("fixed", "champion"):
            if wins["lottery"] and not wins[base]:
                counts["rescue_vs_" + base] += 1
                examples.setdefault("rescue_vs_" + base, seed)
            elif wins[base] and not wins["lottery"]:
                counts["regression_vs_" + base] += 1
                examples.setdefault("regression_vs_" + base, seed)
        counts["different_first_move"] += int(traces["fixed"][0] != traces["lottery"][0])
        counts["different_complete_trace"] += int(traces["fixed"] != traces["lottery"])
        if (i + 1) % 100 == 0:
            print("H301_PROGRESS", players, start, i + 1, flush=True)
    report = {
        "players": players, "start": start, "games": games,
        "counts": dict(sorted(counts.items())),
        "paired_exact_p": {
            base: exact_paired_p(counts["rescue_vs_" + base],
                                 counts["regression_vs_" + base])
            for base in ("fixed", "champion")},
        "witnesses": examples,
        "opening": "H299 public fixed-seat0 versus H300 independent predeal uniform k-seat lottery",
        "tail": "identical legal public rotating claimant plus private monopoly certificate",
        "champion_is_a_separate_benchmark": True,
        "not_a_new_champion_or_holdout": True,
    }
    print("H301_COMPLETE " + json.dumps(report, sort_keys=True), flush=True)
    return report


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("players", type=int, choices=(4, 5, 6))
    p.add_argument("start", type=int)
    p.add_argument("games", type=int, nargs="?", default=GAMES)
    p.add_argument("--audit", type=int, default=GAMES)
    a = p.parse_args()
    cohort(a.players, a.start, a.games, a.audit)
