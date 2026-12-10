"""H368: independently classify H366's actual-four/five/six prefix oracle failures.

No strategy reads live other-player cards. This is a RETROSPECTIVE
omniscient diagnostic applied only to previously frozen public-prefix
development seeds, never a candidate playing policy.
"""
from collections import Counter
from functools import lru_cache
from random import Random
from game import deal, play
from standard_champions import champion_standard
from final_round_reservation import independent_replay
from h366_terminal_synergy_atlas import oracle_two_rounds

BLOCKS = {4: 20243660000, 5: 20253660000, 6: 20263660000}
ROUNDS = {4: 7, 5: 6, 6: 5}


def matching_possible(hands, target):
    """Necessary distinct required-rank cover by <=2 plays per seat.

    This ignores full per-round collision/progress constraints, hence
    failure proves impossibility while success need not imply a win.
    """
    ranks = tuple(range(target, 11))
    n = len(hands)
    supporters = tuple(tuple(i for i, hand in enumerate(hands) if r in hand)
                       for r in ranks)
    if any(not seats for seats in supporters):
        return False
    order = sorted(range(len(ranks)), key=lambda i: len(supporters[i]))
    @lru_cache(maxsize=None)
    def rec(i, used):
        if i == len(order):
            return True
        return any(used[seat] < 2 and rec(i + 1,
                   used[:seat] + (used[seat] + 1,) + used[seat + 1:])
                   for seat in supporters[order[i]])
    return rec(0, (0,) * n)


def analyze(players, start, count):
    assert players in BLOCKS and start in (
        BLOCKS[players], BLOCKS[players] + 10000)
    assert count == 100
    cutoff = ROUNDS[players] - 2
    stats = Counter()
    examples = {}
    for k in range(count):
        seed = start + k
        physical = deal(players, Random(seed))
        policy = champion_standard(players)
        won, history = play(physical, policy, Random(seed + 7500000),
                            trace=True, cards_per_turn=1)
        assert won == (independent_replay(physical, history) > 10)
        assert len(history) <= ROUNDS[players]
        stats["games"] += 1
        stats["champion_wins"] += won
        if won:
            continue
        assert len(history) == ROUNDS[players]
        public = history[:cutoff]
        target = public[-1][2]
        residual = [list(h) for h in physical]
        for _before, moves, _after in public:
            for seat, value in moves:
                residual[seat].remove(value)
        baseline = tuple(v for _p, v in history[cutoff][1])
        oracle = oracle_two_rounds(residual, target, baseline)
        if oracle is not None:
            stats["genie_rescues"] += 1
            stats["rescue_min_changes_%d" % oracle] += 1
            examples.setdefault("genie_rescue", seed)
            continue
        stats["genie_impossible"] += 1
        required = tuple(range(target, 11))
        leftover = Counter(v for h in residual for v in h)
        missing = tuple(r for r in required if leftover[r] == 0)
        short_deadline = len(required) > 2 * players
        matchable = matching_possible(residual, target)
        stats["impossible_missing_required"] += bool(missing)
        stats["impossible_too_many_required_for_two_rows"] += short_deadline
        stats["impossible_failed_capacity_matching"] += not matchable
        if missing:
            reason = "exhausted_rank"
        elif short_deadline:
            reason = "deadline"
        elif not matchable:
            reason = "seat_capacity"
        else:
            reason = "remaining_schedule_or_collision"
        stats["exclusive_" + reason] += 1
        examples.setdefault(reason, {
            "seed": seed, "target": target,
            "residual_hands": tuple(tuple(sorted(h)) for h in residual),
            "missing_ranks": missing,
            "required_ranks": required,
            "public_target_after_each_round": tuple(row[2] for row in public)})
    assert stats["champion_wins"] + stats["genie_rescues"] + stats["genie_impossible"] == count
    return {"players": players, "start": start, "stats": dict(sorted(stats.items())),
            "first_witnesses": examples, "information_status":
            "retrospective original-hand oracle only; not legal during play"}


if __name__ == "__main__":
    import argparse
    import json
    p = argparse.ArgumentParser()
    p.add_argument("--offset", type=int, choices=(0, 10000), required=True)
    args = p.parse_args()
    for n in (4, 5, 6):
        print(json.dumps(analyze(n, BLOCKS[n] + args.offset, 100),
                         sort_keys=True), flush=True)
