"""H520: independent H519 six-block source archive physical replay and tamper.

NO imports of H519 or H516. Each decision reconstructed from own cards,
seat/public predeal role, and public first target only. Source flag check.
"""
import argparse
import json
from collections import Counter
from pathlib import Path
from random import Random

from game import deal,play
from standard_champions import champion_standard

ARCHIVE=Path("H520_CAPTURED_H519_ORIGINAL_OPENINGS.json")
MODES=("champion","rank12_low","tri_low","tri_colored","tri_heavy","tri_high")
METRICS=("through_one","through_two","through_three","through_four",
         "public_necessary_rank_death","triple_spent_rank_1_to_3")

def own_original_opener(hand,n,seat,mode):
    """Distinct reimplementation of fixed public private claimant policy."""
    if n not in (4,5,6) or mode not in MODES[1:]:
        raise ValueError("not a H520 original 4/5/6 opening")
    if mode=="rank12_low":
        first=((0,) if n==4 else (0,1))
        second=((1,2) if n==4 else (2,3))
        if seat in first and 1 in hand: return 1
        if seat in second and 2 in hand: return 2
        c=[v for v in hand if v>=3]
        return min(c or hand)
    group=(((0,),(1,2),(3,)) if n==4 else
           ((0,1),(2,3),(4,)) if n==5 else
           ((0,1),(2,3),(4,5)))
    nominated=next(r for r,g in enumerate(group,1) if seat in g)
    if nominated in hand:
        return nominated
    fillers=[v for v in hand if v>=4]
    allowed=fillers or list(hand)
    if mode=="tri_low":
        return min(allowed)
    if mode=="tri_high":
        return max(allowed)
    if mode=="tri_colored":
        return min(allowed,key=lambda r:((r-4-seat)%7,r))
    if mode=="tri_heavy":
        return min(allowed,key=lambda r:(-hand.count(r),(r-4-seat)%7,r))
    raise ValueError("not frozen mode")

def independently_choose(hands,n,seed,mode):
    if mode=="champion":
        policy=champion_standard(n)
        rng=Random(seed+10000000)
        return tuple((s,policy(tuple(h),1,(),s,rng))
                     for s,h in enumerate(hands))
    return tuple((s,own_original_opener(tuple(h),n,s,mode))
                 for s,h in enumerate(hands))

def physical(hands,moves):
    if tuple(s for s,_ in moves)!=tuple(range(len(hands))):
        raise AssertionError("attributed one card per participant")
    revealed=Counter()
    for s,v in moves:
        if v not in hands[s]:
            raise AssertionError(("illegal own card",s,v))
        revealed[v]+=1
    t=1
    while t<=10 and revealed[t]==1:
        t+=1
    dead=any(revealed[v]==3 for v in range(t,11))
    return {"through_one":int(t>=2),"through_two":int(t>=3),
            "through_three":int(t>=4),"through_four":int(t>=5),
            "public_necessary_rank_death":int(dead),
            "triple_spent_rank_1_to_3":int(any(
                revealed[v]==3 for v in (1,2,3)))},t

def verify(c,games=None):
    n,start=c["players"],c["start"]
    games=c["games"] if games is None else games
    if n not in (4,5,6) or not 1<=games<=c["games"]:
        raise ValueError("original cohort only")
    bits={}
    for mode in MODES:
        bits[mode]={}
        for metric in METRICS:
            b=bytes.fromhex(c["flags_hex"][mode][metric])
            assert len(b)==c["games"] and set(b)<={0,1}
            bits[mode][metric]=b
    counts={m:Counter() for m in MODES}
    for j in range(games):
        seed=start+j
        hands=deal(n,Random(seed))
        assert tuple(map(len,hands))==((8,8,7,7) if n==4 else (30//n,)*n)
        assert Counter(v for h in hands for v in h)==Counter({
            r:3 for r in range(1,11)})
        for mode in MODES:
            moves=independently_choose(hands,n,seed,mode)
            actual,t=physical(hands,moves)
            for k in METRICS:
                assert actual[k]==bits[mode][k][j],(
                    n,seed,mode,k,actual[k],bits[mode][k][j])
                counts[mode][k]+=actual[k]
            if j==0:
                def first(hand,target,history,seat,rng):
                    return dict(moves)[seat] if not history else min(hand)
                _,trace=play(hands,first,Random(seed+90000),
                             cards_per_turn=1,trace=True)
                assert trace[0][1]==moves and trace[0][2]==t
    if games==c["games"]:
        for mode in MODES:
            for metric in METRICS:
                assert counts[mode][metric]==c["metrics"][mode][metric]
    return {"players":n,"start":start,"games":games,
            "every_source_flag_reproduced":True,
            "independent_totals":{k:dict(v) for k,v in counts.items()}}

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--players",type=int,choices=(4,5,6),required=True)
    p.add_argument("--start",type=int,required=True)
    args=p.parse_args()
    archive=json.loads(ARCHIVE.read_text())
    cohort=next(v for v in archive["cohorts"]
                if (v["players"],v["start"])==(args.players,args.start))
    print("H520_PASS "+json.dumps(verify(cohort),sort_keys=True),flush=True)
