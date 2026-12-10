"""H442 independent prospective FOUR/FIVE/SIX original-deck cut-robustness trial.

Uses the already independently tested H433 exact oracle only AFTER
the qualified champion game is played; no actual opponent secret is used
in a live policy choice.
"""
import argparse
import json
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h433_temporal_cut_spectrum_standard import cut_spectrum, CUT, BEFORE, ROUNDS

STARTS={4:(20406640000,20406641000),
        5:(20406650000,20406651000),
        6:(20406660000,20406661000)}
N=300


def original_cohort(players,start,games=N):
    if players not in STARTS or start not in STARTS[players] or games!=N:
        raise ValueError("strict H442 frozen fresh 300-original-development cohorts")
    flags={k:bytearray(games) for k in ("champion","oracle","unique","multiple","early")}
    masks=[]
    counters=Counter()
    examples={}
    for i in range(games):
        seed=start+i
        original=deal(players,Random(seed))
        expected=(8,8,7,7) if players==4 else (30//players,)*players
        assert tuple(map(len,original))==expected
        assert Counter(v for h in original for v in h)==Counter({v:3 for v in range(1,11)})
        won,hist=play(original,champion_standard(players),Random(seed+10000000),
                      trace=True,cards_per_turn=1)
        assert (independent_replay(original,hist)>10)==won
        assert len(hist)<=ROUNDS[players] and (won or len(hist)==ROUNDS[players])
        assert all(tuple(seat for seat,_v in moves)==tuple(range(players))
                   for _before,moves,_after in hist)
        flags["champion"][i]=int(won)
        counters["champion_win"]+=int(won)
        if len(hist)<=CUT[players]:
            assert won
            flags["early"][i]=1
            flags["oracle"][i]=1
            counters["early"]+=1
            masks.append(0)
            continue
        prefix=hist[:CUT[players]]
        remaining=[list(h) for h in original]
        for _before,moves,_after in prefix:
            for seat,value in moves:
                remaining[seat].remove(value)
        assert tuple(map(len,remaining))==BEFORE[players]
        target=prefix[-1][2]
        assert target<=10
        cuts=cut_spectrum(players,target,remaining)["winning_cuts"]
        feasible=len(cuts)>0
        assert feasible or not won
        flags["oracle"][i]=int(feasible)
        flags["unique"][i]=int(len(cuts)==1)
        flags["multiple"][i]=int(len(cuts)>1)
        masks.append(sum(1<<c for c in cuts))
        counters["feasible"]+=int(feasible)
        counters["unique"]+=int(len(cuts)==1)
        counters["multiple"]+=int(len(cuts)>1)
        counters["unique_wins"]+=int(len(cuts)==1 and won)
        counters["multiple_wins"]+=int(len(cuts)>1 and won)
        if feasible and not won:
            examples.setdefault("first_recoverable",dict(seed=seed,target=target,
                                      cuts=cuts,physical_residual=remaining))
        if (i+1)%50==0:
            print("H442_PROGRESS",players,start,i+1,flush=True)
    assert counters["early"]+counters["feasible"]+sum(
        1-flags["oracle"][i] for i in range(games))==games
    assert counters["feasible"]==counters["unique"]+counters["multiple"]
    assert all(flags["champion"][i]<=flags["oracle"][i] for i in range(games))
    out=dict(experiment="H442",players=players,start=start,games=games,
             counts=dict(counters),examples=examples,
             flags_hex={k:bytes(v).hex() for k,v in flags.items()},
             absolute_cut_mask_u16_hex=b"".join(m.to_bytes(2,"little") for m in masks).hex(),
             all_champion_original_physical_games_independently_replayed=True,
             retrospective_hidden_hands_not_used_in_live_policy=True,
             note="Independent fixed prospectively selected samples. Association, not causal or live strategy.")
    print("H442_COMPLETE " + json.dumps(out,sort_keys=True),flush=True)
    return out


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--players",type=int,choices=(4,5,6),required=True)
    p.add_argument("--start",type=int,required=True)
    a=p.parse_args()
    original_cohort(a.players,a.start)
