"""H369 fully independent dynamic tail-oracle mirror of H366 source records.

Reconstruct the physical original game in each of the 600 previously frozen
FOUR/FIVE/SIX deals. Compute perfect-information continuation by backward
terminal feasibility and compare exact counts with archived H366 source.
An omniscient verifier is NOT a legal playing policy.
"""
from collections import Counter
from functools import lru_cache
from itertools import product
from random import Random
import json
from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard

ROUNDS = {4: 7, 5: 6, 6: 5}
STARTS = {4: 20243660000, 5: 20253660000, 6: 20263660000}

def independently_advance(before, actions):
    counts = [0] * 11
    for action in actions:
        counts[action] += 1
    for v in range(before, 11):
        if counts[v] != 1:
            return v
    return 11

def first_row_outcomes(target, residual):
    """Compute which joint next-turn moves admit some winning final row.

    Evaluate all possible first-row choices independently, and check
    final feasibility by recursive one-row survival, memoized per residual.
    """
    seats = len(residual)
    initial = tuple(tuple(sorted(hand)) for hand in residual)
    assert seats in (4, 5, 6)
    @lru_cache(maxsize=None)
    def can_finish(current, hands):
        if current > 10:
            return True
        if any(not hand for hand in hands):
            return False
        return any(independently_advance(current, last) > 10 for last in
                   product(*(tuple(sorted(set(hand))) for hand in hands)))

    good = set()
    for row in product(*(tuple(sorted(set(hand))) for hand in initial)):
        current = independently_advance(target, row)
        nxt = []
        for seat, value in enumerate(row):
            hand = list(initial[seat])
            hand.remove(value)
            nxt.append(tuple(hand))
        if can_finish(current, tuple(nxt)):
            good.add(row)
    return good

def verify_block(players, start, count):
    assert players in STARTS and count == 100
    assert start in (STARTS[players], STARTS[players] + 10000)
    cutoff = ROUNDS[players] - 2
    result = Counter()
    for k in range(count):
        seed = start + k
        physical = deal(players, Random(seed))
        won, hist = play(physical, champion_standard(players),
                         Random(seed + 7500000), trace=True, cards_per_turn=1)
        assert won == (independent_replay(physical, hist) > 10)
        assert len(hist) <= ROUNDS[players]
        result["actual_wins"] += won
        if len(hist) <= cutoff:
            assert won
            result["already_won_before_tail"] += 1
            continue

        remaining = [list(h) for h in physical]
        for _before, moves, _after in hist[:cutoff]:
            for seat, rank in moves:
                remaining[seat].remove(rank)
        assert sorted(map(len, remaining)) == (
            [2, 2, 3, 3] if players == 4 else [2] * players)
        prior_target = hist[cutoff - 1][2]
        good = first_row_outcomes(prior_target, remaining)
        result["investigated"] += 1
        if good:
            result["oracle_possible"] += 1
            if not won:
                result["genie_only_rescues"] += 1
                first = tuple(rank for _seat, rank in hist[cutoff][1])
                best = min(sum(a != b for a, b in zip(first, changed))
                           for changed in good)
                result["minimum_changed_first_tail_seats_%d" % best] += 1
        else:
            result["oracle_impossible"] += 1
            assert not won
    assert result["actual_wins"] + result["genie_only_rescues"] + result["oracle_impossible"] == count
    return dict(result)

def run(offset):
    assert offset in (0, 10000)
    with open("H366_VERIFIED_ALL_COUNT_RESULTS.json", encoding="utf-8") as f:
        archive = json.load(f)["H366_original_source_cohorts"]
    out = []
    for n in (4, 5, 6):
        start = STARTS[n] + offset
        current = verify_block(n, start, 100)
        reference = next(r for r in archive if r["players"] == n and r["start"] == start)
        assert current == reference["stats"], {
            "variant": n, "seed": start,
            "independent": current, "original": reference["stats"]}
        out.append({"players": n, "start": start, "stats": dict(sorted(current.items())),
                    "matches_archived_H366_exactly": True})
    return out

if __name__ == "__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("--offset",type=int,choices=(0,10000),required=True)
    args=p.parse_args()
    for result in run(args.offset):
        print(json.dumps(result,sort_keys=True),flush=True)
