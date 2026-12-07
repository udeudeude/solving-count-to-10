"""H234: rank-time scheduling certificates at the THREE-round cut, STANDARD 4/5/6.

The certifier is playable-information-compatible: each call uses one seat's
OWN residual cards, publicly attributed earlier actions and active-seat count.
The optional exact full-hand oracle appears only in the OFFLINE cohort auditor,
after a complete ordinary champion game has already finished.
"""
import argparse
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h224_terminal_repair_atlas import residual_after_public
from h233_three_round_repair_atlas import (
    CUT3, LAST3, SIZES, consume, independent_advance, three_round_atlas,
)
from h134_prefix_ceiling_standard import omniscient_two_rounds
from standard_champions import champion_standard

STARTS = {
    4: (1661400000, 1662400000),
    5: (1661500000, 1662500000),
    6: (1661600000, 1662600000),
}
COUNT = {4: 300, 5: 300, 6: 140}


def earliest_reachable_round(target, rank, active):
    """Optimistic earliest round a unique rank can join the running sequence.

    Reaching rank v from target t entails >=v-t+1 distinct useful plays.
    Other-player card collisions can only DELAY this bound, never accelerate.
    """
    if not 1 <= target <= rank <= 10 or not active or any(x < 0 for x in active):
        raise ValueError("valid target, future rank and nonnegative active seats")
    cumulative = 0
    for r, seats in enumerate(active):
        cumulative += seats
        if rank - target + 1 <= cumulative:
            return r
    return len(active)


def private_temporal_certificate(own_hand, target, public, active):
    """Necessary single-seat scheduling condition, NOT complete feasibility.

    For each still-needed rank that this seat exclusively holds in ALL
    surviving copies, someone at that seat must play it in a counting round.
    The distinct monopoly ranks must appear in strictly ascending rounds.
    Greedily place each at its public capacity lower-bound; if placement
    runs beyond this seat's remaining turns, no complete win is possible.
    """
    own = Counter(own_hand)
    if not own or not 1 <= target <= 10 or not active:
        raise ValueError("nonempty own hand, target in 1..10, active schedule")
    if not all(isinstance(v, int) and 1 <= v <= 10 for v in own):
        raise ValueError("invalid physical card rank")
    if not all(isinstance(n, int) and n >= 0 for n in active):
        raise ValueError("invalid public active-seat schedule")
    if len(own_hand) > len(active) or any(active[i] < active[i+1]
                                          for i in range(len(active)-1)):
        raise ValueError("incompatible public round schedule")
    shown = Counter(v for _before, moves, _after in public for _seat, v in moves)
    if any(shown[v] > 3 or own[v] + shown[v] > 3 for v in range(1, 11)):
        raise ValueError("public and own cards exceed original 30-card deck")
    monopoly = tuple(v for v in sorted(own) if v >= target
                     and own[v] == 3 - shown[v])
    schedule = []
    preceding = -1
    for v in monopoly:
        earliest = earliest_reachable_round(target, v, active)
        this_round = max(preceding + 1, earliest)
        schedule.append((v, earliest, this_round))
        preceding = this_round
    impossible = bool(schedule and schedule[-1][2] >= len(own_hand))
    return {"impossible": impossible, "monopolies": monopoly,
            "optimistic_schedule": tuple(schedule)}


def certified_fatal_choice(own_hand, chosen, target, public, active):
    """Flag only last-copy actions that guarantee failure under ANY other hands.

    (1) v cannot be counted in THIS round even if EVERY other active seat
        supplies a different consecutive number.
    (2) the same seat exclusively holds an unplayed necessary lower rank,
        so v's sole remaining copy cannot be spent before it.
    """
    if chosen not in own_hand:
        raise ValueError("one actual card must be selected from own hand")
    certificate = private_temporal_certificate(
        own_hand, target, public, active)
    shown = Counter(v for _before, moves, _after in public for _seat, v in moves)
    singleton = (chosen >= target and
                 3 - shown[chosen] == 1 and
                 Counter(own_hand)[chosen] == 1)
    remote = bool(singleton and
                  earliest_reachable_round(target, chosen, active) > 0)
    predecessor = bool(singleton and any(
        v < chosen for v in certificate["monopolies"]))
    return {"fatal": remote or predecessor,
            "unreachable_singleton": remote,
            "private_predecessor": predecessor}


def active_schedule(residual):
    if not 4 <= len(residual) <= 6:
        raise ValueError("STANDARD 4/5/6 ONLY")
    return tuple(sum(len(hand) > r for hand in residual) for r in range(3))


def cohort(players, start, count=None):
    """Replay actual champion play, then classify frozen cut-three positions.

    This function is OFFLINE ONLY. Actual hidden opposing residual cards
    enter three_round_atlas and omniscient_two_rounds only AFTER a complete
    ordinary game is played using champion_standard.
    """
    if players not in STARTS or start not in STARTS[players]:
        raise ValueError("unregistered player count or seed family")
    count = COUNT[players] if count is None else count
    if not 2 <= count <= COUNT[players]:
        raise ValueError("out-of-register cohort size")
    stats = Counter()
    witnesses = {}
    for k in range(count):
        seed = start+k
        original = deal(players, Random(seed))
        assert tuple(map(len, original)) == SIZES[players]
        won, history = play(original, champion_standard(players),
                            Random(seed+10000000), cards_per_turn=1, trace=True)
        assert (independent_replay(original, history) > 10) == won
        for r, (_before, moves, after) in enumerate(history):
            assert tuple(s for s, _v in moves) == tuple(
                s for s, h in enumerate(original) if len(h) > r)
            assert independent_advance(_before,(v for _s,v in moves)) == after
        stats["games"] += 1
        stats["actual_wins"] += int(won)
        if len(history) <= CUT3[players]:
            assert won
            stats["early_wins"] += 1
            stats["oracle_two"] += 1
            stats["oracle_three"] += 1
            continue
        prior = history[:CUT3[players]]
        own_remaining = residual_after_public(original, prior)
        assert tuple(map(len, own_remaining)) == LAST3[players]
        active = active_schedule(own_remaining)
        target = prior[-1][2]
        shown = Counter(v for _t, moves, _a in prior for _s,v in moves)
        extinct = any(shown[v] == 3 for v in range(target, 11))
        capacity = sum(active) < 11-target
        stats["public_extinct"] += int(extinct)
        stats["public_slot_shortfall"] += int(capacity)
        action = tuple(v for _seat, v in history[CUT3[players]][1])
        assert len(action) == players
        assert action == tuple(v for _s,v in history[CUT3[players]][1])
        own_cert = tuple(private_temporal_certificate(
            hand, target, prior, active) for hand in own_remaining)
        impossible = any(c["impossible"] for c in own_cert)
        death = tuple(certified_fatal_choice(
            own_remaining[s], action[s], target, prior, active)
                      for s in range(players))
        fatal = any(x["fatal"] for x in death)
        stats["private_schedule_dead"] += int(impossible)
        stats["private_schedule_dead_supply_alive"] += int(
            impossible and not extinct and not capacity)
        stats["fatal_champion_choice"] += int(fatal)
        stats["remote_singleton_choice"] += int(
            any(x["unreachable_singleton"] for x in death))
        stats["predecessor_singleton_choice"] += int(
            any(x["private_predecessor"] for x in death))
        if impossible:
            witnesses.setdefault("private_schedule_dead", seed)
        if fatal:
            witnesses.setdefault("fatal_champion_choice", seed)

        can_two = bool(omniscient_two_rounds(
            history[CUT3[players]][2], consume(own_remaining, action)))
        atlas = three_round_atlas(target, own_remaining, action)
        can_three = atlas["possible"]
        assert not can_two or can_three
        assert not won or can_two
        assert not impossible or not can_three, (
            "false positive private scheduling certificate",players,seed)
        assert not fatal or not can_two, (
            "false positive doomed action certificate",players,seed)
        assert not extinct or not can_three
        assert not capacity or not can_three
        stats["oracle_two"] += int(can_two)
        stats["oracle_three"] += int(can_three)
        stats["early_only_repair"] += int(can_three and not can_two)
        stats["private_dead_and_oracle_impossible"] += int(
            impossible and not can_three)
        stats["fatal_and_early_repair"] += int(
            fatal and can_three and not can_two)
        stats["fatal_but_irrecoverable"] += int(
            fatal and not can_three)
        stats["raw_alive_oracle_impossible"] += int(
            not extinct and not capacity and not can_three)
        if fatal and can_three:
            witnesses.setdefault("fatal_recoverable", seed)
        if not extinct and not capacity and impossible:
            witnesses.setdefault("new_private_obstruction", seed)
        if k and k%50 == 0:
            print("H234_PROGRESS",players,start,k,flush=True)
    assert stats["actual_wins"] <= stats["oracle_two"] <= stats["oracle_three"]
    print("H234_COMPLETE",players,start,count,
          "stats",dict(sorted(stats.items())),
          "witnesses",witnesses,flush=True)
    return stats


if __name__ == "__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("players",type=int,choices=(4,5,6))
    ap.add_argument("start",type=int)
    ap.add_argument("count",nargs="?",type=int)
    args=ap.parse_args()
    cohort(args.players,args.start,args.count)
