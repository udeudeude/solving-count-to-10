"""H598: independent skeptical reconstruction of all H597 original deal certificates.

NO imports of H597's solver, step(), residual(), or physical verifier.
Enumerates physical alternatives anew and checks every archived per-seed field.
Offline omniscient audit ONLY; champion policies use only private/public data.
"""
import argparse
import json
from collections import Counter
from itertools import product
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard

INPUT = "H597_CAPTURED_ORIGINAL_TERMINAL_RADIUS.json"
LIMIT = {4:7, 5:6, 6:5}
NAME = {4:"four",5:"five",6:"six"}


def independent_advance(t, row):
    c = Counter(row)
    for rank in range(t, 11):
        if c[rank] != 1:
            return rank
    return 11


def physically_remove(hands, row):
    left = [list(h) for h in hands]
    for player, card in enumerate(row):
        assert card in left[player]
        left[player].remove(card)
    return left


def independently_replay_rows(deal_hands, rows):
    n = len(deal_hands)
    stock = [list(h) for h in deal_hands]
    target = 1
    assert n in LIMIT and 1 <= len(rows) <= LIMIT[n]
    for row in rows:
        assert target <= 10 and len(row) == n
        stock = physically_remove(stock, row)
        target = independent_advance(target, row)
    assert target == 11
    return True


def verify_one(n, expected):
    seed = expected["seed"]
    initial = deal(n, Random(seed))
    assert tuple(map(len, initial)) == ((8,8,7,7) if n==4 else
                                        (30//n,)*n)
    assert Counter(v for h in initial for v in h) == Counter({r:3 for r in range(1,11)})
    win, history = play(initial, champion_standard(n), Random(seed + 10000000),
                        trace=True, cards_per_turn=1)
    assert not win and len(history) == LIMIT[n]
    assert independent_replay(initial,history) <= 10
    prefix = history[:LIMIT[n]-2]
    pen = history[LIMIT[n]-2]
    assert pen[0] == expected["first_target"]
    observed = tuple(v for s,v in pen[1])
    assert observed == tuple(expected["champion_penultimate"])
    assert pen[2] == expected["champion_target_after"]
    assert all(tuple(s for s,v in moves) == tuple(range(n))
               for _, moves, _ in history)
    live = [list(hand) for hand in initial]
    for _,moves,_ in prefix:
        live = physically_remove(live, [v for _s,v in moves])
    opts = [tuple(sorted(set(hand))) for hand in live]
    all_rows = 0
    rows_that_win = 0
    total_winning_sequences = 0
    winners_by_distance = Counter()
    winner_tempo_minimal = {}
    winning_examples = {}
    for joint in product(*opts):
        all_rows += 1
        after = independent_advance(pen[0], joint)
        remaining = physically_remove(live, joint)
        if after > 10:
            good_last = [()]
        else:
            good_last = []
            for final in product(*(tuple(sorted(set(hand))) for hand in remaining)):
                if independent_advance(after, final) == 11:
                    good_last.append(final)
        if not good_last:
            continue
        rows_that_win += 1
        total_winning_sequences += len(good_last)
        dist = sum(a != b for a,b in zip(joint,observed))
        winners_by_distance[dist] += 1
        winning_examples.setdefault(dist, (joint, good_last[0]))
        if dist not in winner_tempo_minimal:
            winner_tempo_minimal[dist] = Counter()
        direction = "faster" if after > pen[2] else (
            "slower" if after < pen[2] else "equal")
        winner_tempo_minimal[dist][direction] += 1
    assert rows_that_win > 0, (n,seed)
    minimum = min(winners_by_distance)
    assert minimum >= 1
    assert all(winners_by_distance.get(d,0)==0 for d in range(minimum))
    assert expected["min_distance"] == minimum
    assert expected["legal_joint_rows"] == all_rows
    assert expected["winning_joint_rows"] == rows_that_win
    assert expected["winning_final_sequences"] == total_winning_sequences
    assert {int(k):v for k,v in expected["winning_rows_by_distance"].items()} == dict(winners_by_distance)
    assert expected["min_distance_tempos"] == dict(winner_tempo_minimal[minimum])
    assert expected["minimal_winning_joint_rows"] == winners_by_distance[minimum]
    prefix_rows = [tuple(v for _s,v in moves) for _t,moves,_after in prefix]
    suffix = [tuple(row) for row in expected["winning_suffix"]]
    assert len(suffix) in (1,2)
    assert sum(a != b for a,b in zip(suffix[0], observed)) == minimum
    independently_replay_rows(initial, prefix_rows+suffix)
    for row in expected["slower_minimum_suffix"] or []:
        assert len(row)==n
    if expected["slower_minimum_suffix"]:
        slow = [tuple(row) for row in expected["slower_minimum_suffix"]]
        assert independent_advance(pen[0],slow[0]) < pen[2]
        assert sum(a != b for a,b in zip(slow[0], observed)) == minimum
        independently_replay_rows(initial, prefix_rows+slow)
    spent = Counter(v for _t,moves,_after in history[:LIMIT[n]-1] for _s,v in moves)
    missing = [rank for rank in range(pen[2],11) if spent[rank]==3]
    assert missing == expected["public_missing"]
    assert (not missing) == expected["rank_silent"]
    return minimum, expected["rank_silent"]


def study(n):
    with open(INPUT,encoding="utf-8") as f:
        source=json.load(f)
    assert source["source_run"]==49027772439
    records=source["results"][NAME[n]]["cases"]
    assert len(records)=={4:12,5:15,6:30}[n]
    distribution=Counter()
    for rec in records:
        d,silent=verify_one(n,rec)
        distribution["distance_"+str(d)] += 1
        distribution[("silent_" if silent else "visible_")+str(d)] += 1
        distribution["total"] += 1
    assert distribution["total"] == source["results"][NAME[n]]["totals"]["total"]
    for d in (1,2,3):
        assert distribution["distance_"+str(d)] == source["results"][NAME[n]]["totals"].get("min_distance_"+str(d),0)
    print("H598_INDEPENDENT_PASS "+json.dumps(dict(players=n, verified=distribution["total"],
           distributions=dict(sorted(distribution.items())),
           provenance="Independent physical original-deal re-enumeration, no H597 imports; open-hand postgame audit, not live policy"),sort_keys=True), flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--players",required=True,type=int,choices=(4,5,6))
    a=p.parse_args()
    study(a.players)
