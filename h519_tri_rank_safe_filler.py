"""H519 FROZEN prospective 4/5/6 original three-rank ownership and safe filler.

One card per player, private own-hand multiplicity only, predealt public roles.
First row ONLY. New SEPARATE original seeds, not championship holdouts.
"""
import argparse
import json
from collections import Counter
from math import comb
from random import Random

from game import deal
from h516_two_rank_claimant_opening import choose_original as h516_open

BLOCKS={n:(20410000000+10000*n,20410001000+10000*n) for n in (4,5,6)}
MODES=("champion","rank12_low","tri_low","tri_colored","tri_heavy","tri_high")
METRICS=("through_one","through_two","through_three","through_four",
         "public_necessary_rank_death","triple_spent_rank_1_to_3")
ROLE={4:((0,),(1,2),(3,)),5:((0,1),(2,3),(4,)),
      6:((0,1),(2,3),(4,5))}

def fallback_probability(n):
    """EXACT probability any player has no rank >=4 in original hands."""
    sizes=(8,8,7,7) if n==4 else (30//n,)*n
    # Disjoint original hands: two different hands cannot each fit entirely
    # inside the nine physical cards of ranks 1,2,3.
    assert min(sizes)*2>9
    return sum(comb(9,k)/comb(30,k) for k in sizes)

def private_move(hand,seat,n,mode):
    """Pure private response to public stage 0; never inspect another hand."""
    if mode not in MODES[2:] or n not in ROLE:
        raise ValueError("H519 prospective own-hand mode only")
    if not hand:
        raise ValueError("no card to play")
    chosen=next(rank for rank,group in enumerate(ROLE[n],1) if seat in group)
    if chosen in hand:
        return chosen,False,False
    future=[v for v in hand if v>=4]
    forced=not future
    allowed=future or list(hand)
    counts=Counter(hand)
    if mode=="tri_low":
        v=min(allowed)
    elif mode=="tri_high":
        v=max(allowed)
    elif mode=="tri_colored":
        v=min(allowed,key=lambda x:((x-4-seat)%7,x))
    elif mode=="tri_heavy":
        v=min(allowed,key=lambda x:(-counts[x],(x-4-seat)%7,x))
    else:
        raise ValueError("bad frozen H519 arm")
    return v,forced,bool(v>=4 and counts[v]>=2)

def choose_opening(hands,n,seed,mode):
    if mode in ("champion","rank12_low"):
        old="champion" if mode=="champion" else "rank12_low"
        moves=h516_open(hands,n,seed,old)
        return moves,0,0
    moves=[];forced=0;heavy=0
    for seat,h in enumerate(hands):
        val,one,two=private_move(tuple(h),seat,n,mode)
        assert val in h
        moves.append((seat,val))
        forced+=one
        heavy+=two
    return tuple(moves),forced,heavy

def independent_physical(hands,moves):
    n=len(hands)
    assert tuple(s for s,_ in moves)==tuple(range(n))
    public=Counter()
    for s,r in moves:
        assert r in hands[s]
        public[r]+=1
    t=1
    while t<=10 and public[t]==1:
        t+=1
    doomed=tuple(r for r in range(t,11) if public[r]==3)
    return {"through_one":int(t>=2),
            "through_two":int(t>=3),
            "through_three":int(t>=4),
            "through_four":int(t>=5),
            "public_necessary_rank_death":int(bool(doomed)),
            "triple_spent_rank_1_to_3":int(any(public[r]==3 for r in (1,2,3)))},t,doomed

def paired_p(a,b):
    k=a+b
    return min(1.,2*sum(comb(k,i) for i in range(min(a,b)+1))/2**k) if k else 1.

def trial(n,start,games=500):
    if n not in BLOCKS or start not in BLOCKS[n] or not 2<=games<=500:
        raise ValueError("H519 only prospective original seed blocks 4/5/6")
    flags={m:{k:bytearray(games) for k in METRICS} for m in MODES}
    targets={m:Counter() for m in MODES}
    examples={}
    forced=Counter();heavy=Counter()
    for i in range(games):
        seed=start+i
        hands=deal(n,Random(seed))
        assert tuple(map(len,hands))==((8,8,7,7) if n==4 else (30//n,)*n)
        assert Counter(v for h in hands for v in h)==Counter({
            k:3 for k in range(1,11)})
        observed={}
        for m in MODES:
            moves,filler_forced,dup=choose_opening(hands,n,seed,m)
            sc,target,doomed=independent_physical(hands,moves)
            targets[m][str(target)]+=1
            for k in METRICS:
                flags[m][k][i]=sc[k]
            observed[m]=(moves,sc,doomed)
            forced[m]+=filler_forced;heavy[m]+=dup
            if m=="tri_heavy":
                # Rigorous physical mutex: two players cannot both own two
                # copies of the same original rank. Thus no two different
                # heavy filler seats can select the same rank.
                filled=[(seat,rank) for seat,rank in moves
                        if rank>=4 and Counter(hands[seat])[rank]>=2
                        and seat not in ROLE[n][0]+ROLE[n][1]+ROLE[n][2]
                        ]
                assert len({rank for _,rank in filled})==len(filled)
        for m in MODES[1:]:
            for k in ("through_three","public_necessary_rank_death"):
                a=observed["champion"][1][k]
                b=observed[m][1][k]
                if a!=b:
                    examples.setdefault(m+"_"+k+("_better" if b>a else "_worse"),{
                        "seed":seed,
                        "champion":observed["champion"][0],
                        "challenger":observed[m][0],
                        "champion_doomed":observed["champion"][2],
                        "challenger_doomed":observed[m][2]})
        if (i+1)%100==0:
            print("H519_PROGRESS",n,start,i+1,flush=True)
    counts={m:{k:sum(v) for k,v in metrics.items()}
            for m,metrics in flags.items()}
    paired={}
    for m in MODES[1:]:
        paired[m]={}
        for k in METRICS:
            a,b=flags["champion"][k],flags[m][k]
            r=sum(x==0 and y==1 for x,y in zip(a,b))
            d=sum(x==1 and y==0 for x,y in zip(a,b))
            assert r-d==counts[m][k]-counts["champion"][k]
            paired[m][k]={"better":r,"worse":d,"p":paired_p(r,d)}
    out={"experiment":"H519","players":n,"start":start,"games":games,
         "metrics":counts,"paired_vs_champion":paired,
         "first_row_targets":{m:dict(v) for m,v in targets.items()},
         "forced_low_rank_fillers":dict(forced),
         "privately_duplicated_future_fillers":dict(heavy),
         "exact_any_seat_no_future_filler_probability":fallback_probability(n),
         "examples":examples,
         "flags_hex":{m:{k:bytes(v).hex() for k,v in z.items()}
                      for m,z in flags.items()},
         "status":"fresh legal original first-row only; no complete-game wins or holdouts"}
    print("H519_COMPLETE "+json.dumps(out,sort_keys=True),flush=True)
    return out

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--players",type=int,choices=(4,5,6),required=True)
    p.add_argument("--start",type=int,required=True)
    p.add_argument("--games",type=int,default=500)
    a=p.parse_args()
    trial(a.players,a.start,a.games)
