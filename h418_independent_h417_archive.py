"""H418 independent H417 archive audit, arithmetic and skeptical physical witnesses.

Source H417 does NOT implement or import this verifier. Raw cohort winner
bytes are lifted from the H417 GitHub original-game job logs unchanged.
"""
import json
from collections import Counter
from copy import deepcopy
from itertools import product
from pathlib import Path
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard

FILE = Path(__file__).with_name("H418_VERIFIED_H417_ORIGINAL_RECORDS.json")
RUN_ID = 48592387684
SOURCE_COMMIT = "cb657adaf43ddfa7be33f6b0cb8881380c78b778"
STARTS = {
    4: (20405740000, 20405741000),
    5: (20405750000, 20405751000),
    6: (20405760000, 20405761000),
}
CUT = {4:6, 5:4, 6:3}

def _physical_tail(players, target, hands, picks):
    """Independent direct counting; does not call H417's oracle."""
    counter = Counter(picks)
    while target <= 10 and counter[target] == 1:
        target += 1
    if target > 10:
        return True
    if players == 4:
        return False
    forced = []
    for h, pick in zip(hands, picks):
        rest = list(h)
        rest.remove(pick)
        if len(rest) != 1:
            raise AssertionError("non-final remaining hand")
        forced.append(rest[0])
    counter = Counter(forced)
    while target <= 10 and counter[target] == 1:
        target += 1
    return target > 10

def _witness_physical(players, case):
    """Recreate the original deal and game, then an entirely separate oracle."""
    seed = case["seed"]
    actual = deal(players, Random(seed))
    won, history = play(actual, champion_standard(players), Random(seed+10000000),
                        trace=True, cards_per_turn=1)
    assert (independent_replay(actual, history) > 10) == won
    assert not won and len(history) >= CUT[players]+1
    hist = history[:CUT[players]]
    target = hist[-1][2]
    remaining = [list(h) for h in actual]
    for _before,moves,_after in hist:
        for seat,rank in moves:
            remaining[seat].remove(rank)
    pick = tuple(v for _seat,v in history[CUT[players]][1])
    possible = list(product(*(sorted(set(h)) for h in remaining)))
    winners = [p for p in possible if _physical_tail(players,target,remaining,p)]
    dist = None if not winners else min(sum(a!=b for a,b in zip(pick,p)) for p in winners)
    assert case["target"] == target
    assert tuple(case["incumbent"]) == pick
    assert case["options"] == len(possible)
    assert case["winning_options"] == len(winners)
    assert case["minimum_joint_switches"] == dist
    if dist is not None:
        nearest = tuple(case["nearest_joint_action"])
        assert nearest in winners and sum(a!=b for a,b in zip(pick,nearest))==dist

def _unpack(s):
    raw = bytes.fromhex(s)
    assert len(raw) == 300 and set(raw).issubset({0,1})
    return raw

def verify(data, check_witnesses=True):
    assert data["source_run_id"] == RUN_ID
    assert data["source_commit"] == SOURCE_COMMIT
    assert len(data["records"]) == 6
    assert len({r["source_job_id"] for r in data["records"]}) == 6
    expected = {(p,s) for p, starts in STARTS.items() for s in starts}
    assert {(r["players"],r["start"]) for r in data["records"]} == expected
    pooled={}
    for p, starts in STARTS.items():
        total=Counter(); distances=Counter()
        for start in starts:
            d=next(r for r in data["records"] if (r["players"],r["start"])==(p,start))
            assert d["experiment"]=="H417" and d["games"]==300
            assert d["original_deck"] is True and d["full_independent_physical_replay"] is True
            flags={k:_unpack(v) for k,v in d["winner_flags_hex"].items()}
            assert set(flags)=={"champion_win","oracle_possible","radius_one","radius_two_plus",
                                "already_won_before_cut","extinct"}
            expected_result = Counter(games=300)
            for i in range(300):
                champ,oracle,one,multi,early,extinct=(flags[k][i] for k in
                    ("champion_win","oracle_possible","radius_one","radius_two_plus",
                     "already_won_before_cut","extinct"))
                assert champ <= oracle and early <= champ and extinct <= 1-oracle
                assert one+multi == oracle-champ
                expected_result["champion_wins"]+=champ
                expected_result["oracle_physically_possible"]+=oracle
                expected_result["early_wins"]+=early
                expected_result["late_winnable_losses"]+=oracle-champ
                expected_result["late_unwinnable_losses"]+=1-oracle
                expected_result["extinct_losses"]+=extinct
                expected_result["scheduling_impossible_losses"]+=1-oracle-extinct
            assert dict(expected_result)==d["results"]
            distances_here={int(k):v for k,v in d["rescue_radii"].items()}
            assert all(1<=k<=({4:2,5:5,6:6}[p]) and v>=0 for k,v in distances_here.items())
            assert sum(distances_here.values())==sum(flags["oracle_possible"])-sum(flags["champion_win"])
            assert distances_here.get(1,0)==sum(flags["radius_one"])
            assert sum(v for k,v in distances_here.items() if k>=2)==sum(flags["radius_two_plus"])
            for label,case in d["first_witnesses"].items():
                idx=case["seed"]-start
                assert 0<=idx<300
                assert not flags["champion_win"][idx]
                assert case["champion_won"] is False
                if label=="impossible":
                    assert not flags["oracle_possible"][idx]
                    assert case["winning_options"]==0
                else:
                    assert label.startswith("radius_")
                    radius=int(label.split("_")[1])
                    assert case["minimum_joint_switches"]==radius
                    assert flags["oracle_possible"][idx]
                if check_witnesses:
                    _witness_physical(p,case)
            total.update(expected_result)
            distances.update(distances_here)
        pooled[p]=dict(games=600,champion_wins=total["champion_wins"],
          oracle_physically_possible=total["oracle_physically_possible"],
          hindsight_extra=total["late_winnable_losses"],
          extinct_losses=total["extinct_losses"],
          scheduling_impossible_losses=total["scheduling_impossible_losses"],
          rescue_radii=dict(distances))
        assert total["games"]==600
    return pooled

def audit():
    result=verify(json.loads(FILE.read_text()))
    print("H418_INDEPENDENT_ORIGINAL_ARCHIVE_PASS "+json.dumps(result,sort_keys=True))
    return result

if __name__=="__main__":
    audit()
