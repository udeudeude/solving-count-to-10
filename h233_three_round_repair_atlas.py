"""H233: exact three-round vs two-round omniscient headroom, STANDARD 4/5/6.

This is a retrospective, non-playable diagnostic. Actual full residual private hands
enter the oracle only AFTER the frozen champion has independently finished its
game; no actual other-player hand is supplied to any live decision.
"""
import argparse
from collections import Counter
from itertools import product
from random import Random

from game import deal, play
from standard_champions import champion_standard
from final_round_reservation import independent_replay
from h134_prefix_ceiling_standard import omniscient_two_rounds
from h224_terminal_repair_atlas import residual_after_public

CUT3 = {4: 5, 5: 3, 6: 2}
SIZES = {4: (8, 8, 7, 7), 5: (6,)*5, 6: (5,)*6}
LAST3 = {4: (3, 3, 2, 2), 5: (3,)*5, 6: (3,)*6}
STARTS = {4: (1651400000, 1652400000),
          5: (1651500000, 1652500000),
          6: (1651600000, 1652600000)}
COUNT = {4: 250, 5: 250, 6: 120}


def independent_advance(target, values):
    """Unique simultaneous counts, independently of game.play."""
    counts = Counter(values)
    while target <= 10 and counts[target] == 1:
        target += 1
    return target


def consume(residual, joint):
    """Remove exactly the chosen rank from each active physical hand."""
    if len(joint) != len(residual):
        raise ValueError("exactly one action per active seat required")
    tails = []
    for hand, choice in zip(residual, joint):
        if choice not in hand:
            raise ValueError("action absent from residual hand")
        tail = list(hand)
        tail.remove(choice)
        tails.append(tuple(tail))
    return tuple(tails)


def three_round_atlas(target, residual, champion_first=None):
    """Exact omniscient 3-round feasibility and viable first-action geometry.

    Enumerates each DISTINCT simultaneous first-round rank action. Finishes
    the remaining two rounds by exhaustive offline physical enumeration.
    Counts first actions that allow *some* later winning completion.
    """
    if not 4 <= len(residual) <= 6 or any(not 1 <= len(h) <= 3 for h in residual):
        raise ValueError("FOUR/FIVE/SIX, one to three cards each required")
    if champion_first is not None:
        consume(residual, champion_first)  # verify action is physically legal
    options = tuple(tuple(sorted(set(hand))) for hand in residual)
    nfirst = 1
    for choices in options:
        nfirst *= len(choices)
    viable = 0
    min_changed = None
    witness = None
    for first in product(*options):
        after = independent_advance(target, first)
        if after > 10 or omniscient_two_rounds(after, consume(residual, first)):
            viable += 1
            if witness is None:
                witness = first
            if champion_first is not None:
                distance = sum(a != b for a, b in zip(first, champion_first))
                if min_changed is None or distance < min_changed:
                    min_changed = distance
                    witness = first
    if champion_first is not None and viable:
        assert min_changed is not None
    return {
        "possible": bool(viable),
        "viable_first": viable,
        "all_first": nfirst,
        "minimum_first_seats_to_change": min_changed,
        "example_first": witness,
    }


def cohort(players, start, count=None):
    if players not in CUT3 or start not in STARTS[players]:
        raise ValueError("use registered STANDARD players and independent starts")
    if count is None:
        count = COUNT[players]
    if not 2 <= count <= COUNT[players]:
        raise ValueError("out-of-register count")
    stats = Counter()
    witnesses = {}
    for k in range(count):
        seed = start+k
        physical = deal(players, Random(seed))
        if tuple(map(len, physical)) != SIZES[players]:
            raise AssertionError("original 30-card one-per-active-seat deal")
        champion = champion_standard(players)
        won, history = play(physical, champion, Random(seed+10000000),
                            cards_per_turn=1, trace=True)
        assert (independent_replay(physical, history) > 10) == won
        for r, (_before, moves, after) in enumerate(history):
            expected = tuple(s for s, size in enumerate(SIZES[players])
                             if size > r)
            assert tuple(s for s, _v in moves) == expected
            assert independent_advance(_before, (v for _s, v in moves)) == after
        stats["games"] += 1
        stats["actual_wins"] += int(won)
        if len(history) <= CUT3[players]:
            assert won and history[-1][2] > 10
            stats["won_before_three_cut"] += 1
            stats["oracle_three_wins"] += 1
            stats["oracle_two_wins"] += 1
            continue
        initial = residual_after_public(physical, history[:CUT3[players]])
        assert tuple(map(len, initial)) == LAST3[players]
        first_moves = history[CUT3[players]][1]
        assert tuple(p for p, _v in first_moves) == tuple(range(players))
        first = tuple(v for _seat, v in first_moves)
        target = history[CUT3[players]][0]
        actual_after = independent_advance(target, first)
        assert history[CUT3[players]][2] == actual_after
        tail = consume(initial, first)
        can_two = omniscient_two_rounds(actual_after, tail)
        atlas = three_round_atlas(target, initial, first)
        can_three = atlas["possible"]
        assert not can_two or can_three
        assert not won or can_two
        stats["reached_three_cut"] += 1
        stats["oracle_three_wins"] += int(can_three)
        stats["oracle_two_wins"] += int(can_two)
        stats["three_vs_two_extra"] += int(can_three and not can_two)
        stats["two_vs_actual_extra"] += int(can_two and not won)
        stats["three_vs_actual_extra"] += int(can_three and not won)
        stats["three_impossible"] += int(not can_three)
        stats["first_options_total"] += atlas["all_first"]
        stats["viable_first_total"] += atlas["viable_first"]
        if can_three and not can_two:
            distance = atlas["minimum_first_seats_to_change"]
            assert distance is not None and distance >= 1
            stats[f"early_repair_needs_{distance}_seats"] += 1
            witnesses.setdefault(f"early_repair_{distance}_seats", seed)
        if can_two and not won:
            witnesses.setdefault("late_coordination_loss", seed)
        if not can_three:
            witnesses.setdefault("physically_doomed_three_cut", seed)
        if (k+1) % 30 == 0:
            print("H233_PROGRESS", players, start, k+1, flush=True)
    assert stats["actual_wins"] <= stats["oracle_two_wins"] <= stats["oracle_three_wins"]
    assert stats["three_vs_two_extra"] == (
        stats["oracle_three_wins"]-stats["oracle_two_wins"])
    assert stats["three_vs_actual_extra"] == (
        stats["oracle_three_wins"]-stats["actual_wins"])
    assert stats["three_vs_actual_extra"] == (
        stats["three_vs_two_extra"]+stats["two_vs_actual_extra"])
    print("H233_COMPLETE", players, start, count,
          "stats", dict(sorted(stats.items())),
          "witnesses", witnesses, flush=True)
    return stats


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("players", type=int, choices=(4,5,6))
    p.add_argument("start", type=int)
    p.add_argument("count", nargs="?",type=int)
    a = p.parse_args()
    cohort(a.players, a.start, a.count)
