"""H523 prospectively frozen ORIGINAL 4/5/6 first-row nominee geometry.

A legitimate private-hand choice; no observation of anyone else's cards. This
is opening-only development evidence, NOT complete-game victory evidence.
"""
import argparse
import json
from collections import Counter
from random import Random
from game import deal,play
from h519_tri_rank_safe_filler import choose_opening,independent_physical,paired_p

BLOCKS={n:(20410200000+10000*n,20410201000+10000*n) for n in (4,5,6)}
MODES=("champion","h519_chart","front_single","back_single")
METRICS=("through_one","through_two","through_three","through_four",
         "public_necessary_rank_death")
GROUPS={
    4:{"front_single":((0,),(2,3),(1,)),
       "back_single":((2,),(0,1),(3,))},
    5:{"front_single":((0,),(1,2),(3,4)),
       "back_single":((0,1),(4,),(2,3))},
    6:{"front_single":((0,),(1,2),(3,4,5)),
       "back_single":((0,1,2),(3,4),(5,))},
}

def private_first_card(hand,seat,n,groups):
    """All inputs are predeal-public except the acting player's own hand."""
    if n not in GROUPS or not hand or not 0<=seat<n:
        raise ValueError("nonempty original one-card FOUR/FIVE/SIX only")
    flat=[s for g in groups for s in g]
    if len(groups)!=3 or sorted(flat)!=list(range(n)):
        raise ValueError("claimant groups must partition all seats")
    nominee=next(rank for rank,group in enumerate(groups,1) if seat in group)
    if nominee in hand:
        return nominee
    future=[v for v in hand if v>=4]
    allowed=future or list(hand)
    multiplicity=Counter(hand)
    return min(allowed,key=lambda v:(-multiplicity[v],(v-4-seat)%7,v))

def opening(hands,n,seed,mode):
    if mode in ("champion","h519_chart"):
        return choose_opening(hands,n,seed,
                              "champion" if mode=="champion" else "tri_heavy")[0]
    if n not in GROUPS or mode not in GROUPS[n]:
        raise ValueError("invalid frozen H523 layout")
    chart=GROUPS[n][mode]
    return tuple((seat,private_first_card(tuple(hand),seat,n,chart))
                 for seat,hand in enumerate(hands))

def trial(n,start,games=500):
    if n not in BLOCKS or start not in BLOCKS[n] or not 2<=games<=500:
        raise ValueError("frozen new original development cohorts only")
    flags={m:{k:bytearray(games) for k in METRICS} for m in MODES}
    targets={m:Counter() for m in MODES}
    examples={}
    for i in range(games):
        seed=start+i
        hands=deal(n,Random(seed))
        assert tuple(map(len,hands))==((8,8,7,7) if n==4 else (30//n,)*n)
        assert Counter(c for h in hands for c in h)==Counter({c:3 for c in range(1,11)})
        outcomes={}
        for mode in MODES:
            moves=opening(hands,n,seed,mode)
            assert tuple(s for s,v in moves)==tuple(range(n))
            assert all(v in hands[s] for s,v in moves)
            metric,t,doomed=independent_physical(hands,moves)
            for k in METRICS:
                flags[mode][k][i]=metric[k]
            targets[mode][str(t)]+=1
            outcomes[mode]=(moves,metric,doomed)
        for mode in MODES[1:]:
            for metric in ("through_three","public_necessary_rank_death"):
                a=outcomes["champion"][1][metric]
                b=outcomes[mode][1][metric]
                if a!=b:
                    key=mode+"_"+metric+("_up" if b>a else "_down")
                    examples.setdefault(key,{"seed":seed,
                        "champion":outcomes["champion"][0],
                        "challenger":outcomes[mode][0],
                        "champion_doomed":outcomes["champion"][2],
                        "challenger_doomed":outcomes[mode][2]})
        if (i+1)%100==0:
            print("H523_PROGRESS",n,start,i+1,flush=True)
    totals={m:{k:sum(bits) for k,bits in z.items()} for m,z in flags.items()}
    paired={}
    for m in MODES[1:]:
        paired[m]={}
        for k in METRICS:
            a,b=flags["champion"][k],flags[m][k]
            rescue=sum(x==0 and y==1 for x,y in zip(a,b))
            regress=sum(x==1 and y==0 for x,y in zip(a,b))
            assert rescue-regress==totals[m][k]-totals["champion"][k]
            paired[m][k]={"rescues":rescue,"regressions":regress,
                          "two_sided_p":paired_p(rescue,regress)}
    out={"experiment":"H523","players":n,"seed_start":start,"games":games,
         "original_30_card_one_card":True,
         "opening_only":True,"championship_holdouts_used":False,
         "groups":{m:GROUPS[n][m] for m in ("front_single","back_single")},
         "metrics":totals,"paired":paired,"first_row_targets":
              {m:dict(t) for m,t in targets.items()},
         "examples":examples,
         "flags_hex":{m:{k:bytes(v).hex() for k,v in z.items()}
                      for m,z in flags.items()}}
    print("H523_COMPLETE "+json.dumps(out,sort_keys=True),flush=True)
    return out

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--players",type=int,choices=(4,5,6),required=True)
    p.add_argument("--start",type=int,required=True)
    p.add_argument("--games",type=int,default=500)
    a=p.parse_args()
    trial(a.players,a.start,a.games)
