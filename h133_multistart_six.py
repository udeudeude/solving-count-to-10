"""H133: multistart exact common-information coordination for SIX STANDARD.

Every player can reconstruct the same hypothetical physical hand worlds
from the first three *public attributable* rounds. The actual decision
receives only this player's unplayed pair, not opponents' private cards.
This is an exploratory candidate; not an independently established champion.
"""
from collections import Counter
from dataclasses import dataclass
from math import sqrt
from random import Random

from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from game import deal, play
from last_copy_shield_standard import paired
from standard_champions import champion_standard, pre_h126_six


@dataclass(frozen=True)
class H133MultiStartSix:
    cap: int = 10000
    passes: int = 2

    def __post_init__(self):
        if self.cap not in (100, 2000, 10000) or self.passes not in (1, 2, 3):
            raise ValueError("invalid fixed public complexity convention")

    def __call__(self, hand, target, history, player, rng):
        base = pre_h126_six()(hand, target, history, player, rng)
        if len(history) != 3 or len(hand) != 2:
            return base
        tables, mass, statistics = exact_public_team_plan_six(
            tuple(history), self.cap, self.passes, "forward",
            "h116", "initial", "portfolio")
        if not tables:
            return base
        pair = tuple(sorted(hand))
        if pair not in tables[player]:
            raise AssertionError(("physical private pair excluded from public support",
                                  player, pair))
        chosen = tables[player][pair]
        if chosen not in hand:
            raise AssertionError("nonphysical suggested rank")
        return chosen


def cohort(start, count, audit=15):
    """Paired DEVELOPMENT only; do not treat these as independent holdouts."""
    if count < 2 or audit < 0:
        raise ValueError("requires at least two physical deals")
    champion, challenger = champion_standard(6), H133MultiStartSix()
    out = {"champion": bytearray(count), "multistart": bytearray(count)}
    stats = Counter()
    witnesses = {}
    expected_gains = []
    for i in range(count):
        seed = start + i
        hands = deal(6, Random(seed))
        a, old = play(hands, champion, Random(seed + 10000000),
                      cards_per_turn=1, trace=True)
        b, new = play(hands, challenger, Random(seed + 10000000),
                      cards_per_turn=1, trace=True)
        out["champion"][i] = a
        out["multistart"][i] = b
        assert old[:3] == new[:3], ("opening changed", seed)
        if i < audit or old != new:
            for won, trace in ((a, old), (b, new)):
                assert (independent_replay(hands, trace) > 10) == won, seed
                assert all(tuple(p for p, _v in moves) ==
                           tuple(p for p, hand in enumerate(hands)
                                 if len(hand) > rnd)
                           for rnd, (_before, moves, _after)
                           in enumerate(trace)), seed
        if old != new:
            stats["changed_games"] += 1
            witnesses.setdefault("first_changed", seed)
        if b and not a:
            stats["rescues"] += 1
            witnesses.setdefault("rescue", seed)
        if a and not b:
            stats["regressions"] += 1
            witnesses.setdefault("regression", seed)
        gain = 0.0
        if len(old) > 3:
            prefix = old[:3]
            original, m0, s0 = exact_public_team_plan_six(
                prefix, 10000, 2, "forward", "h116", "initial", "baseline")
            proposal, m1, s1 = exact_public_team_plan_six(
                prefix, 10000, 2, "forward", "h116", "initial", "portfolio")
            assert m0 == m1, seed
            assert s0[0] == s1[0] and s0[1] == s1[1], seed
            assert s1[2] >= s0[2], seed
            if m1:
                stats["planned_public_prefixes"] += 1
                if proposal != original:
                    stats["changed_public_tables"] += 1
                if s1[2] > s0[2]:
                    stats["strict_expected_improvements"] += 1
                    witnesses.setdefault("positive_expected", seed)
                gain = (s1[2] - s0[2]) / m1
            else:
                assert not proposal and not original
                stats["skipped_prefixes"] += 1
        expected_gains.append(gain)
        if (i + 1) % 50 == 0:
            print("H133_PROGRESS", start, i + 1,
                  {k: sum(v) for k, v in out.items()}, flush=True)
    r, l, d, half = paired(out["multistart"], out["champion"])
    assert (r, l) == (stats["rescues"], stats["regressions"])
    avg = sum(expected_gains) / count
    var = sum((v - avg)**2 for v in expected_gains) / (count - 1)
    print("H133_RESULT", start, count, "wins",
          {k: sum(v) for k, v in out.items()},
          "rescues", r, "regressions", l,
          "delta_pp", round(d, 6), "half95_pp", round(half, 6),
          "exact_expected_delta_pp", round(100 * avg, 6),
          "expected_half95_pp", round(100 * 1.96 * sqrt(var / count), 6),
          "stats", dict(stats), "witnesses", witnesses, flush=True)
    return out


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("start", type=int)
    parser.add_argument("count", type=int)
    parser.add_argument("--audit", type=int, default=15)
    args = parser.parse_args()
    cohort(args.start, args.count, args.audit)
