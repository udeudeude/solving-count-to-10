"""H235: first irreversible public rank extinction in original STANDARD games.

This is a fully PUBLIC trace auditor, not an omniscient strategy. It identifies
the first round after which all three physical copies of a still-needed rank
have been played. It distinguishes simultaneous multiple-copy consumption from
sequential consumption. We do NOT infer a causal intervention from the label.
"""
import argparse
from collections import Counter, defaultdict
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h233_three_round_repair_atlas import CUT3, SIZES, independent_advance
from standard_champions import champion_standard

STARTS = {
    4: (1671400000, 1672400000),
    5: (1671500000, 1672500000),
    6: (1671600000, 1672600000),
}
COUNT = {4: 700, 5: 700, 6: 300}


def first_fatal_public_extinction(history):
    """Return first observed exhaustion of a still-needed rank, else None.

    The return value is computed from PUBLIC attributed simultaneous plays
    alone. first_round is 1-based. If several essential ranks perish in the
    same first fatal round, classify the LOWEST one and preserve the count.
    """
    spent = Counter()
    by_rank = defaultdict(list)
    next_target = 1
    for r, (before, moves, after) in enumerate(history, 1):
        if before != next_target or not 1 <= before <= 10:
            raise ValueError("invalid or continuing-after-win public prefix")
        seats = tuple(seat for seat, _value in moves)
        if len(seats) != len(set(seats)) or any(not isinstance(seat, int)
                                               or seat < 0 for seat in seats):
            raise ValueError("each active actor plays exactly once")
        values = tuple(value for _seat, value in moves)
        if not values or any(not isinstance(v, int) or not 1 <= v <= 10
                             for v in values):
            raise ValueError("invalid public card ranks")
        if independent_advance(before, values) != after:
            raise ValueError("public counting transition fails independent audit")
        before_spent = spent.copy()
        same_round = Counter(values)
        for v, n in same_round.items():
            spent[v] += n
            by_rank[v].append(n)
            if spent[v] > 3:
                raise ValueError("impossible original 30-card multiplicity")
        next_target = after
        if after <= 10:
            new_dead = tuple(v for v in range(after, 11)
                             if spent[v] == 3 and before_spent[v] < 3)
            if new_dead:
                rank = new_dead[0]
                pattern = tuple(by_rank[rank])
                assert sum(pattern) == 3 and pattern[-1] == same_round[rank]
                return {
                    "first_round": r,
                    "rank": rank,
                    "all_newly_dead": new_dead,
                    "count_newly_dead": len(new_dead),
                    "target_before": before,
                    "target_after": after,
                    "distance_from_frontier": rank-after,
                    "copies_this_round": same_round[rank],
                    "pattern": pattern,
                    "simultaneous_collision": same_round[rank] >= 2,
                    "spent_prior": before_spent[rank],
                }
        if after > 10 and r < len(history):
            raise ValueError("plays after reaching eleven")
    return None


def cohort(players, start, count=None, audit=8):
    if players not in COUNT or start not in STARTS[players]:
        raise ValueError("nonregistered original STANDARD count/seed family")
    count = COUNT[players] if count is None else count
    if not 2 <= count <= COUNT[players] or not 0 <= audit <= count:
        raise ValueError("invalid frozen sample count or audit setting")
    stats = Counter()
    witnesses = {}
    policy = champion_standard(players)
    for k in range(count):
        seed = start+k
        original = deal(players, Random(seed))
        assert tuple(map(len, original)) == SIZES[players]
        won, trace = play(original, policy, Random(seed+10000000),
                          cards_per_turn=1, trace=True)
        if k < audit or (not won and k % 67 == 0):
            assert (independent_replay(original, trace)>10) == won
        for r, (_before, moves, _after) in enumerate(trace):
            assert tuple(s for s, _v in moves) == tuple(
                s for s, size in enumerate(SIZES[players]) if size > r)
        stats["games"] += 1
        stats["actual_wins"] += int(won)
        if won:
            stats["victories"] += 1
        else:
            stats["losses"] += 1
        event = first_fatal_public_extinction(trace)
        if event is None:
            if not won:
                stats["losses_without_rank_extinction"] += 1
                witnesses.setdefault("nonextinct_loss", seed)
        else:
            if won:
                raise AssertionError(("winning history already irrecoverable",seed,event))
            stats["losses_with_rank_extinction"] += 1
            r = event["first_round"]
            stats["first_death_round_"+str(r)] += 1
            stats["first_death_rank_"+str(event["rank"])] += 1
            stats["first_death_pattern_"+"-".join(map(str,event["pattern"]))] += 1
            stats["first_death_this_round_"+str(event["copies_this_round"])] += 1
            stats["first_death_simultaneous_duplicate"] += int(
                event["simultaneous_collision"])
            stats["first_death_singleton_final"] += int(
                not event["simultaneous_collision"])
            stats["first_death_before_or_at_three_cut"] += int(r <= CUT3[players])
            stats["first_death_after_three_cut"] += int(r > CUT3[players])
            stats["multiple_ranks_die_together"] += int(
                event["count_newly_dead"] > 1)
            if event["distance_from_frontier"] == 0:
                stats["death_at_current_target"] += 1
            else:
                stats["death_of_future_rank"] += 1
            witnesses.setdefault(
                "duplicate_fatal" if event["simultaneous_collision"]
                else "singleton_fatal", seed)
            witnesses.setdefault("first_death_round_"+str(r),seed)
        if (k+1) % 100 == 0:
            print("H235_PROGRESS",players,start,k+1,flush=True)
    assert stats["games"] == stats["victories"] + stats["losses"]
    assert stats["losses"] == (stats["losses_without_rank_extinction"]+
                              stats["losses_with_rank_extinction"])
    assert stats["losses_with_rank_extinction"] == (
        stats["first_death_simultaneous_duplicate"] +
        stats["first_death_singleton_final"])
    print("H235_COMPLETE",players,start,count,
          "stats",dict(sorted(stats.items())),
          "witnesses",witnesses,flush=True)
    return stats


if __name__ == "__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("players",type=int,choices=(4,5,6))
    ap.add_argument("start",type=int)
    ap.add_argument("count",type=int,nargs="?")
    args=ap.parse_args()
    cohort(args.players,args.start,args.count)
