"""H228: expanded exact ORIGINAL-30-card SIX coordinated ending, frozen opening.

All hypothetical worlds come from the public attributable history under H116.
Each player independently chooses ONLY from its own remaining cards. No postdeal
communication, real opponent hands, or oracle information enter live policies.
"""
import argparse
from collections import Counter
from dataclasses import dataclass
from random import Random

from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from game import deal, play
from h196_bidirectional_six import H196BidirectionalSix, exact_paired_p

SEEDS = (1591600000, 1592600000)
COUNT = 400


def old_plan(history):
    return exact_public_team_plan_six(
        tuple(history), 10000, 2, "best", "h116", "initial", "portfolio")


def expanded_plan(history):
    return exact_public_team_plan_six(
        tuple(history), 10000, 3, "best_four", "h116", "initial",
        "portfolio_parity")


@dataclass(frozen=True)
class H228ParityPortfolioSix:
    """Publicly fixed 9-start, 4-order, 3-sweep exact team planning."""
    def __call__(self, hand, target, history, seat, rng):
        old = H196BidirectionalSix()
        if len(history) != 3 or len(hand) != 2:
            return old(hand, target, history, seat, rng)
        tables, mass, stats = expanded_plan(tuple(history))
        if not tables:
            return old(hand, target, history, seat, rng)
        own = tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("real private pair excluded by public posterior",
                                  seat, own))
        card = tables[seat][own]
        if card not in hand:
            raise AssertionError(("absent private card", seat, card))
        return card


def cohort(start, count=COUNT):
    if start not in SEEDS or not 2 <= count <= COUNT:
        raise ValueError("frozen H228 original SIX development only")
    policies = (H196BidirectionalSix(), H228ParityPortfolioSix())
    results = (bytearray(count), bytearray(count))
    diagnostics = Counter()
    witnesses = {}
    conditional_gain = 0.0
    for i in range(count):
        seed = start+i
        hands = deal(6, Random(seed))
        assert tuple(map(len, hands)) == (5,)*6
        histories = []
        for j, policy in enumerate(policies):
            success, history = play(hands, policy, Random(seed+10000000),
                                    cards_per_turn=1, trace=True)
            assert success == (independent_replay(hands, history) > 10)
            assert all(tuple(p for p, _v in moves) == tuple(range(6))
                       for _before, moves, _after in history)
            histories.append(history)
            results[j][i] = int(success)
        assert histories[0][:3] == histories[1][:3], (
            "policy altered original opening", seed)
        if len(histories[0]) > 3:
            public = tuple(histories[0][:3])
            before, bmass, binfo = old_plan(public)
            after, amass, ainfo = expanded_plan(public)
            assert bool(before) == bool(after)
            assert bmass == amass
            assert binfo[0] == ainfo[0]
            if after:
                diagnostics["eligible"] += 1
                assert 0 < amass and ainfo[2] >= binfo[2]
                if ainfo[2] > binfo[2]:
                    diagnostics["strict_expected_gain"] += 1
                    witnesses.setdefault("exact_gain", seed)
                conditional_gain += (ainfo[2]-binfo[2])/amass
            else:
                diagnostics["skipped"] += 1
                assert histories[0] == histories[1], (
                    "fallback must remain exactly H196", seed)
        else:
            diagnostics["opening_win"] += 1
        if histories[0] != histories[1]:
            diagnostics["changed_trace"] += 1
        if results[1][i] and not results[0][i]:
            witnesses.setdefault("rescue", seed)
        if results[0][i] and not results[1][i]:
            witnesses.setdefault("regression", seed)
        if (i+1) % 50 == 0:
            print("H228_PROGRESS", start, i+1,
                  "wins", (sum(results[0]), sum(results[1])), flush=True)
    rescues = sum(int(new and not old)
                  for old, new in zip(results[0], results[1]))
    regressions = sum(int(old and not new)
                      for old, new in zip(results[0], results[1]))
    print("H228_COMPLETE", start, count,
          "wins", {"H196": sum(results[0]), "H228": sum(results[1])},
          "rescues", rescues, "regressions", regressions,
          "delta_pp", 100*(rescues-regressions)/count,
          "paired_exact_p", exact_paired_p(rescues, regressions),
          "diagnostics", dict(diagnostics),
          "sum_conditional_expected_gain_pp", 100*conditional_gain,
          "witnesses", witnesses, flush=True)
    return results


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("start", type=int, choices=SEEDS)
    p.add_argument("count", nargs="?", type=int, default=COUNT)
    a = p.parse_args()
    cohort(a.start, a.count)
