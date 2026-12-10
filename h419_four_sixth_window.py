"""H419: exact retrospective sixth-row intervention window, FOUR STANDARD.

Retrospective omniscient physical-hand audit only. Champion's actual decisions
never receive other players' unplayed cards. Only 7 genuine four-seat rounds;
seat 0/1's unplayed eighth card is never used.
"""
import argparse, json
from collections import Counter
from itertools import product
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard

STARTS=(20405740000,20405741000)  # reuse H417 development for CAUSAL COMPARISON
GAMES=300

def _advance(t,chosen):
    counts=Counter(chosen)
    while t<=10 and counts[t]==1:
        t+=1
    return t

def sixth_window(target,hands,incumbent):
    """Exact schedule exists from after FIVE, with distance to 6th-row policy."""
    if tuple(map(len,hands))!=(3,3,2,2):
        raise ValueError("FOUR after five original rounds has 3/3/2/2")
    if len(incumbent)!=4 or any(a not in h for a,h in zip(incumbent,hands)):
        raise ValueError("sixth row must be a legal physical action")
    successful=[]
    first_total=0
    for choices in product(*(sorted(set(h)) for h in hands)):
        first_total+=1
        after=_advance(target,choices)
        if after>10:
            successful.append(choices)
            continue
        if any(v not in (1,2,3,4,5,6,7,8,9,10) for v in choices):
            raise AssertionError("non-card")
        rem=[list(h) for h in hands]
        for i,v in enumerate(choices):
            rem[i].remove(v)
        assert tuple(map(len,rem))==(2,2,1,1)
        if any(_advance(after,second)>10 for second in
               product(*(sorted(set(h)) for h in rem))):
            successful.append(choices)
    d=None if not successful else min(sum(a!=b for a,b in zip(incumbent,c)) for c in successful)
    return dict(first_options=first_total,winning_first_actions=len(successful),
                min_sixth_row_switches=d,
                winning_first_example=(successful[0] if successful else None))

def last_round_possible(target,hands):
    """FOUR after SIX: just 4 terminal options, no fake eighth round."""
    if tuple(map(len,hands))!=(2,2,1,1):
        raise ValueError("wrong after-six geometry")
    return any(_advance(target,p)>10 for p in product(*(sorted(set(h)) for h in hands)))

def examine(seed):
    hands=deal(4,Random(seed))
    assert tuple(map(len,hands))==(8,8,7,7)
    assert Counter(v for h in hands for v in h)==Counter({i:3 for i in range(1,11)})
    won,trace=play(hands,champion_standard(4),Random(seed+10000000),
                   cards_per_turn=1,trace=True)
    assert (independent_replay(hands,trace)>10)==won
    assert len(trace)<=7 and (won or len(trace)==7)
    assert all(tuple(s for s,_v in moves)==(0,1,2,3) for _t,moves,_a in trace)
    if len(trace)<=5:
        assert won
        return dict(seed=seed,champion_won=True,early_won_before_six=True)
    rem5=[list(h) for h in hands]
    for _t,moves,_after in trace[:5]:
        for seat,v in moves:rem5[seat].remove(v)
    six_action=tuple(v for seat,v in trace[5][1])
    d=sixth_window(trace[4][2],rem5,six_action)
    rem6=[list(h) for h in rem5]
    for seat,v in trace[5][1]:rem6[seat].remove(v)
    feasible6=True if trace[5][2]>10 else last_round_possible(trace[5][2],rem6)
    possible5=d["min_sixth_row_switches"] is not None
    assert possible5 or not feasible6
    assert not won or possible5
    assert not won or feasible6
    if not won and not feasible6 and possible5:
        assert d["min_sixth_row_switches"]>=1
    return dict(seed=seed,champion_won=bool(won),early_won_before_six=False,
       feasible_after_five=possible5,feasible_after_six=feasible6,
       sixth_action=six_action,target_after_five=trace[4][2],
       target_after_six=trace[5][2],**d)

def cohort(start,games=GAMES):
    if start not in STARTS or not 2<=games<=GAMES:
        raise ValueError("frozen H417 development seeds only")
    stats=Counter();radii=Counter();first={}
    flags={k:bytearray(games) for k in
           ("champion","feasible_after_five","feasible_after_six",
            "irreversible_at_six","early")}
    for i in range(games):
        d=examine(start+i)
        won=d["champion_won"]
        early=d["early_won_before_six"]
        five=won if early else d["feasible_after_five"]
        six=won if early else d["feasible_after_six"]
        critical=not won and five and not six
        flags["champion"][i]=int(won)
        flags["feasible_after_five"][i]=int(five)
        flags["feasible_after_six"][i]=int(six)
        flags["irreversible_at_six"][i]=int(critical)
        flags["early"][i]=int(early)
        stats["games"]+=1
        stats["champion_wins"]+=int(won)
        stats["oracle_possible_after_five"]+=int(five)
        stats["oracle_possible_after_six"]+=int(six)
        stats["preexisting_dead_after_five"]+=int(not five)
        stats["newly_irreversible_in_sixth_round"]+=int(critical)
        stats["still_recoverable_after_six"]+=int(six and not won)
        stats["early_winners"]+=int(early)
        if critical:
            radius=d["min_sixth_row_switches"]
            radii[radius]+=1
            first.setdefault("critical_radius_"+str(radius),d)
        if not five: first.setdefault("already_dead_at_five",d)
        if six and not won:first.setdefault("alive_after_six_loss",d)
        if (i+1)%50==0:print("H419_PROGRESS",start,i+1,flush=True)
    assert stats["oracle_possible_after_five"]>=stats["oracle_possible_after_six"]>=stats["champion_wins"]
    assert stats["newly_irreversible_in_sixth_round"]==sum(radii.values())
    assert stats["oracle_possible_after_five"]-stats["oracle_possible_after_six"]==sum(radii.values())
    out=dict(experiment="H419",start=start,players=4,games=games,
      source_independently_replayed_all=True,
      stats=dict(stats),critical_sixth_radii=dict(radii),
      flags_hex={k:bytes(v).hex() for k,v in flags.items()},first_witnesses=first,
      warning="Omniscient retrospective feasibility after H384 fixed 5-round prefix; same development seeds as H417, NOT independent holdouts; no playable new strategy.")
    print("H419_COMPLETE "+json.dumps(out,sort_keys=True),flush=True)
    return out

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--start",type=int,required=True)
    p.add_argument("--games",type=int,default=GAMES)
    a=p.parse_args()
    cohort(a.start,a.games)
