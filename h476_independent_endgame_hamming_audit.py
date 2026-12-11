"""H476 independent H475 audit: complete physical replay and exhaustive responses.

Does not import H475's scoring, mask, residual, enumeration or counts.
Reads frozen literal original-H475 job stdout records and independently
reconstructs them from deterministic original 30-card deals and actual H384,
H398, H196 game policies. No opponent cards are supplied to any player.
"""
import argparse
import copy
import json
from collections import Counter
from itertools import product
from random import Random

from game import play
from standard_champions import champion_standard

PHASE = {4:6,5:4,6:3}
LIMIT = {4:7,5:6,6:5}
STARTS = {n:(20408200000+10000*n,20408201000+10000*n) for n in (4,5,6)}


def dealer(n, seed):
    """Independent literal physical dealer, crosscheck original rank multiset."""
    deck = [v for v in range(1,11) for _ in range(3)]
    Random(seed).shuffle(deck)
    hands = [deck[j::n] for j in range(n)]
    assert Counter(c for h in hands for c in h) == Counter({r:3 for r in range(1,11)})
    assert tuple(len(h) for h in hands) == (
        (8,8,7,7) if n==4 else (30//n,)*n)
    return hands


def step(t, played):
    while t<=10 and played.count(t)==1:
        t+=1
    return t


def replay(hands, trace, n):
    cards=[list(h) for h in hands]
    t=1
    for ix,(before,moves,after) in enumerate(trace):
        assert ix<LIMIT[n]
        assert before==t and t<=10
        assert len(moves)==n and [j for j,c in moves]==list(range(n))
        values=[]
        for seat,value in moves:
            assert value in cards[seat]
            cards[seat].remove(value)
            values.append(value)
        t=step(t,values)
        assert t==after
    assert t>10 or len(trace)==LIMIT[n]
    if n==4 and t<=10:
        assert list(map(len,cards))==[1,1,0,0]
    return t>10


def finish(n, target, hands, chosen):
    remaining=[]
    for h,v in zip(hands,chosen):
        a=list(h)
        assert v in a
        a.remove(v)
        remaining.append(a)
    t=step(target,list(chosen))
    if t>10:
        return True
    if n==4:
        return False
    assert all(len(h)==1 for h in remaining)
    return step(t,[h[0] for h in remaining])>10


def mirror_block(n,start,games=300):
    assert n in PHASE and start in STARTS[n] and 2<=games<=300
    counts=Counter()
    flags={name:bytearray(games) for name in
           ("champion","one_flip","two_flips","oracle")}
    witnesses={}
    for k in range(games):
        seed=start+k
        physical=dealer(n,seed)
        won,trace=play(physical,champion_standard(n),Random(seed+10000000),
                       cards_per_turn=1,trace=True)
        assert replay(physical,trace,n)==won
        flags["champion"][k]=int(won)
        counts["games"]+=1
        counts["champion_wins"]+=int(won)
        idx=PHASE[n]
        if len(trace)<=idx:
            assert won
            counts["early_wins"]+=1
            flags["oracle"][k]=flags["one_flip"][k]=flags["two_flips"][k]=1
            continue
        private=[list(h) for h in physical]
        for _t,moves,_after in trace[:idx]:
            for seat,v in moves:private[seat].remove(v)
        private=tuple(tuple(sorted(h)) for h in private)
        expected=(2,2,1,1) if n==4 else (2,)*n
        assert tuple(len(h) for h in private)==expected
        t=trace[idx][0]
        assert t==trace[idx-1][2]
        choices=tuple(sorted(set(h)) for h in private)
        actual=tuple(c for j,c in trace[idx][1])
        assert all(c in h for c,h in zip(actual,private))
        winning=[]
        for plays in product(*choices):
            if finish(n,t,private,plays):winning.append(plays)
        dim=sum(len(c)==2 for c in choices)
        total=1<<dim
        assert len(list(product(*choices)))==total
        assert finish(n,t,private,actual)==won
        assert (actual in winning)==won
        distances=[sum(a!=b for a,b in zip(actual,plays)) for plays in winning]
        dist=min(distances,default=None)
        free=[j for j,c in enumerate(choices) if len(c)==2]
        def bitmask(play):
            return sum(1<<i for i,j in enumerate(free)
                       if play[j]==choices[j][1])
        actual_mask=bitmask(actual)
        closest=(min(winning,key=lambda plays:
                     (sum(a!=b for a,b in zip(actual,plays)),bitmask(plays)))
                 if winning else None)
        counts["phase_reached"]+=1
        counts["possible_vertex_profiles"]+=total
        counts["winning_vertex_profiles"]+=len(winning)
        counts["dimensions_"+str(dim)]+=1
        if won:counts["phase_champion_wins"]+=1
        elif dist is None:counts["loss_impossible_fixed_prefix"]+=1
        elif dist==1:counts["loss_repair_distance_1"]+=1
        else:
            assert dist>=2
            counts["loss_repair_distance_2plus"]+=1
            counts["loss_repair_distance_"+str(dist)]+=1
        if dist is not None:
            counts["positions_physically_winnable"]+=1
            counts["winning_basin_size_"+str(min(len(winning),8))]+=1
        flags["oracle"][k]=int(dist is not None)
        flags["one_flip"][k]=int(dist is not None and dist<=1)
        flags["two_flips"][k]=int(dist is not None and dist<=2)
        label=("already_won" if won else "impossible" if dist is None
               else "distance_"+str(dist))
        if label not in witnesses:
            witnesses[label]=dict(
                seed=seed,target=t,actual_play=list(actual),
                response_hands_after_game=[list(h) for h in private],
                dimension=dim,winning_profiles=len(winning),
                nearest_mask=bitmask(closest) if closest else None,
                actual_mask=actual_mask)
    return dict(players=n,start=start,games=games,
                observations=dict(counts),
                wins={name:sum(f) for name,f in flags.items()},
                flags_hex={name:bytes(f).hex() for name,f in flags.items()},
                witnesses=witnesses)


def compare_record(expected, observed):
    """Fail closed: compare original source bytes, counters and exact cases."""
    assert expected["experiment"]=="H475"
    for key in ("players","start","games","observations","wins","flags_hex",
                "witnesses"):
        assert expected[key]==observed[key],("H475 original mismatch",key)
    for b in expected["flags_hex"].values():
        assert len(bytes.fromhex(b))==expected["games"]
    return True


def audit_archive(path,players=None,start=None):
    with open(path,encoding="utf-8") as f:
        archive=json.load(f)
    records=archive["source_job_results"]
    assert len(records)==6
    assert {(rec["players"],rec["start"]) for rec in records} == {
        (n,s) for n in (4,5,6) for s in STARTS[n]}
    for record in records:
        if players is not None and record["players"]!=players:continue
        if start is not None and record["start"]!=start:continue
        mirror=mirror_block(record["players"],record["start"],record["games"])
        compare_record(record,mirror)
        print("H476_AUDIT_PASS",record["players"],record["start"],
              record["games"],json.dumps(mirror["wins"],sort_keys=True),
              flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--archive",required=True)
    parser.add_argument("--players",type=int,choices=(4,5,6))
    parser.add_argument("--start",type=int)
    opts=parser.parse_args()
    audit_archive(opts.archive,opts.players,opts.start)
