"""H224: exact post-hoc final-two-round repair atlas for original STANDARD play.

Retrospective DIAGNOSTIC only. The full private residual hands are used
exclusively by this offline omniscient enumerator, NEVER by the live policies.
Reuses the two untouched H223 seed families to explain its zero rescues.
All original one-card physical plays and the independent replay are checked.
"""
import argparse
from collections import Counter
from itertools import product
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h223_certified_veto_standard import (
    CUT, COUNT, STARTS, SIZES, frozen_champion, H223CertifiedTerminal)


def independent_advance(target, values):
    """Reimplement unique-rank simultaneous advancement, without game.play."""
    counts = Counter(values)
    while target <= 10 and counts[target] == 1:
        target += 1
    return target


def terminal_finish(target, residual, picks):
    """Return exact outcome of two rounds: first picks then forced last cards.

    For FOUR the surviving per-seat sizes are 2/2/1/1; FIVE and SIX are
    2 each. Distinct *physical actions* are ranks, not card identities.
    """
    if len(residual) != len(picks):
        raise ValueError("one action per seat")
    remaining = []
    for hand, value in zip(residual, picks):
        hand = list(hand)
        if value not in hand:
            raise ValueError("selected rank not in private residual hand")
        hand.remove(value)
        if len(hand) > 1:
            raise ValueError("terminal residual hand must have at most two cards")
        remaining.append(hand)
    after_first = independent_advance(target, picks)
    if after_first > 10:
        return True
    forced_last = tuple(h[0] for h in remaining if h)
    return independent_advance(after_first, forced_last) > 10


def exact_repair_atlas(target, residual, old_picks, veto_picks):
    """Enumerate all 4/32/64 simultaneous penultimate rank choices.

    A winner that differs from the champion's chosen joint action in k
    seats requires at least k changed penultimate decisions. Compute
    minima, the count of winning joint choices and one canonical witness.
    """
    n = len(residual)
    if n not in (4, 5, 6) or len(old_picks) != n or len(veto_picks) != n:
        raise ValueError("FOUR/FIVE/SIX and both complete seat plans required")
    choices = tuple(tuple(sorted(set(hand))) for hand in residual)
    if any(not c for c in choices):
        raise ValueError("every seat must have a card")
    if any(old_picks[i] not in choices[i] or veto_picks[i] not in choices[i]
           for i in range(n)):
        raise ValueError("unphysical champion or veto action")
    win_old = terminal_finish(target, residual, old_picks)
    win_veto = terminal_finish(target, residual, veto_picks)
    wins = 0
    min_old = None
    min_veto = None
    witness = None
    by_distance_old = Counter()
    for joint in product(*choices):
        if not terminal_finish(target, residual, joint):
            continue
        wins += 1
        dist_old = sum(a != b for a, b in zip(joint, old_picks))
        dist_veto = sum(a != b for a, b in zip(joint, veto_picks))
        by_distance_old[dist_old] += 1
        if min_old is None or dist_old < min_old:
            min_old = dist_old
            witness = joint
        if min_veto is None or dist_veto < min_veto:
            min_veto = dist_veto
    assert (wins > 0) == (min_old is not None)
    assert (min_old == 0) == win_old
    assert (min_veto == 0) == win_veto
    return {"winning_joint_choices": wins,
            "min_champion_changes": min_old,
            "min_veto_changes": min_veto,
            "by_champion_distance": dict(by_distance_old),
            "example_winning_plan": witness}


def residual_after_public(physical, opening):
    residual = [list(h) for h in physical]
    for _before, moves, _after in opening:
        for seat, value in moves:
            residual[seat].remove(value)
    return tuple(tuple(h) for h in residual)


def cohort(players, start, count=COUNT):
    if players not in CUT or start not in STARTS[players] or not 2 <= count <= COUNT:
        raise ValueError("H224 reuses frozen H223 primary-count source blocks only")
    champion = frozen_champion(players)
    veto = H223CertifiedTerminal(players)
    stats = Counter()
    witnesses = {}
    for k in range(count):
        seed = start + k
        physical = deal(players, Random(seed))
        assert tuple(map(len, physical)) == SIZES[players]
        oldwon, oldtrace = play(
            physical, champion, Random(seed+10000000), cards_per_turn=1, trace=True)
        newwon, newtrace = play(
            physical, veto, Random(seed+10000000), cards_per_turn=1, trace=True)
        assert oldtrace[:CUT[players]] == newtrace[:CUT[players]]
        assert (independent_replay(physical, oldtrace) > 10) == oldwon
        assert (independent_replay(physical, newtrace) > 10) == newwon
        assert not oldwon or newwon  # H223 proved strict nonregression.
        stats["games"] += 1
        stats["old_wins"] += int(oldwon)
        stats["veto_wins"] += int(newwon)
        if len(oldtrace) <= CUT[players]:
            stats["finished_before_terminal"] += 1
            continue
        residual = residual_after_public(physical, oldtrace[:CUT[players]])
        target = oldtrace[CUT[players]][0]
        old_picks = tuple(v for _p, v in oldtrace[CUT[players]][1])
        veto_picks = tuple(v for _p, v in newtrace[CUT[players]][1])
        assert tuple(p for p,_v in oldtrace[CUT[players]][1]) == tuple(range(players))
        assert tuple(p for p,_v in newtrace[CUT[players]][1]) == tuple(range(players))
        assert (len(residual[0]),len(residual[1])) == (2,2)
        assert all(len(h)==(2 if players != 4 or seat < 2 else 1)
                   for seat,h in enumerate(residual))
        assert terminal_finish(target, residual, old_picks) == oldwon
        assert terminal_finish(target, residual, veto_picks) == newwon
        atlas = exact_repair_atlas(target, residual, old_picks, veto_picks)
        can = atlas["winning_joint_choices"] > 0
        changed = old_picks != veto_picks
        stats["terminal_reached"] += 1
        stats["oracle_can_win"] += int(can)
        stats["champion_lost_but_salvageable"] += int(can and not oldwon)
        stats["veto_lost_but_salvageable"] += int(can and not newwon)
        stats["changed_plan"] += int(changed)
        stats["changed_and_oracle_impossible"] += int(changed and not can)
        stats["changed_and_oracle_possible"] += int(changed and can)
        if changed:
            stats["changed_and_baseline_won"] += int(oldwon)
            assert not oldwon
            witnesses.setdefault("first_veto",seed)
            witnesses.setdefault("changed_oracle_possible" if can
                                 else "changed_oracle_impossible",seed)
        if can and not oldwon:
            distance = atlas["min_champion_changes"]
            assert distance is not None and distance>=1
            stats[f"salvage_requires_{distance}_seat_changes"] += 1
            if changed:
                stats[f"changed_salvage_requires_{distance}_changes"] += 1
            witnesses.setdefault(f"salvage_min_{distance}",seed)
        if (k+1)%100 == 0:
            print("H224_PROGRESS",players,start,k+1,flush=True)
    print("H224_COMPLETE",players,start,count,
          "counts",dict(sorted(stats.items())),
          "witnesses",witnesses,flush=True)
    return stats


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(4,5,6))
    p.add_argument("start",type=int)
    p.add_argument("count",nargs="?",type=int,default=COUNT)
    args=p.parse_args()
    cohort(args.players,args.start,args.count)
