"""H514 first-row ORIGINAL STANDARD opening-contention paired experimental assay.

This is deliberately NOT a full-game challenger. Compare a novel legal
distributed slotted contention protocol against champion's genuine FIRST ROW
without illegally reusing champion's later policy-conditioned posterior.
"""
import argparse
import json
from collections import Counter
from math import comb
from random import Random

from game import deal
from standard_champions import champion_standard
from h513_private_contention_thinning import closed_form_best

BLOCKS={n:(20409800000+n*10000,20409801000+n*10000)
        for n in (4,5,6)}
MODES=("champion","optimal_private","uniform_third",
       "naive_own","always_offer")
COINS={"optimal_private":514013,"uniform_third":514017,
       "naive_own":514019,"always_offer":514023}


def paired_p(r,d):
    k=r+d
    return min(1.0,2*sum(comb(k,i) for i in range(min(r,d)+1))/2**k) if k else 1.0


def owner_class(hands):
    q=sorted(Counter(hand).get(1,0) for hand in hands)
    nonzero=tuple(n for n in q if n)
    assert sum(nonzero)==3
    return { (1,1,1):"triple", (1,2):"pair",
            (3,):"monopoly"}[nonzero]


def choose_open(hands,n,seed,mode,best):
    """Returns only own-hand/public-info permissible one-card choices."""
    moves=[]
    if mode=="champion":
        policy=champion_standard(n)
        rng=Random(seed+10000000)
        for s,hand in enumerate(hands):
            rank=policy(tuple(hand),1,(),s,rng)
            assert isinstance(rank,int) and rank in hand
            moves.append((s,rank))
    else:
        rng=Random(seed+10000000+COINS[mode])
        for s,hand in enumerate(hands):
            own=Counter(hand)[1]
            if mode=="optimal_private":
                prob=best["optimal_q_one_copy"] if own==1 else 1.
            elif mode=="uniform_third":
                prob=1/3
            elif mode=="naive_own":
                prob={1:1/3,2:1/2,3:1}.get(own,0)
            elif mode=="always_offer":
                prob=1.
            else:
                raise ValueError("not frozen H514 mode")
            transmit=(own>0 and rng.random()<prob)
            rank=1 if transmit else min(v for v in hand if v!=1)
            assert rank in hand
            moves.append((s,rank))
    return tuple(moves)


def independent_open_score(hands,moves):
    """Separate physical one-row scorer, fully attributable rank outcomes."""
    assert len(hands)==len(moves)
    assert tuple(s for s,_ in moves)==tuple(range(len(hands)))
    counts=Counter()
    for s,v in moves:
        assert v in hands[s]
        counts[v]+=1
    t=1
    while t<=10 and counts[t]==1:
        t+=1
    return {"rank1_singleton":int(counts[1]==1),
            "target_after":t,
            "rank1_dead":int(counts[1]==3),
            "rank1_copies_played":counts[1]}


def trial(n,start,games=500):
    if n not in BLOCKS or start not in BLOCKS[n] or not 2<=games<=500:
        raise ValueError("H514 only preregistered fresh 4/5/6 blocks")
    best=closed_form_best(n)
    flags={m:bytearray(games) for m in MODES}
    targets={m:Counter() for m in MODES}
    counts={m:Counter() for m in MODES}
    ownership=Counter()
    split={m:Counter() for m in MODES}
    examples={}
    for k in range(games):
        seed=start+k
        hands=deal(n,Random(seed))
        assert Counter(v for h in hands for v in h)==Counter({r:3 for r in range(1,11)})
        assert list(map(len,hands))==([8,8,7,7] if n==4 else [30//n]*n)
        cls=owner_class(hands)
        ownership[cls]+=1
        observations={}
        for mode in MODES:
            moves=choose_open(hands,n,seed,mode,best)
            score=independent_open_score(hands,moves)
            flags[mode][k]=score["rank1_singleton"]
            targets[mode][str(score["target_after"])]+=1
            counts[mode]["rank1_copies_"+str(score["rank1_copies_played"])]+=1
            if score["rank1_dead"]:
                counts[mode]["rank1_irreversibly_dead"]+=1
            if score["rank1_singleton"]:
                counts[mode]["rank1_counted"]+=1
            split[mode][cls+"_counted"]+=score["rank1_singleton"]
            observations[mode]=(moves,score)
        original=observations["champion"][1]["rank1_singleton"]
        for mode in MODES[1:]:
            changed=observations[mode][1]["rank1_singleton"]
            if changed>original:
                examples.setdefault(mode+"_better",
                                    {"seed":seed,"class":cls,
                                     "champion":observations["champion"][0],
                                     "challenger":observations[mode][0]})
            if changed<original:
                examples.setdefault(mode+"_worse",
                                    {"seed":seed,"class":cls,
                                     "champion":observations["champion"][0],
                                     "challenger":observations[mode][0]})
        if (k+1)%100==0:
            print("H514_PROGRESS",n,start,k+1,flush=True)
    counted={m:sum(flags[m]) for m in MODES}
    paired={}
    for m in MODES[1:]:
        r=sum(a and not b for a,b in zip(flags[m],flags["champion"]))
        d=sum(b and not a for a,b in zip(flags[m],flags["champion"]))
        paired[m]={"better":r,"worse":d,"net":r-d,"p":paired_p(r,d)}
        assert counted[m]-counted["champion"]==r-d
    result={"experiment":"H514","players":n,"start":start,"games":games,
            "counted_first_rank":counted,
            "against_champion_first_rank":paired,
            "rank1_multiplicity_class":dict(ownership),
            "target_after_one_row":{m:dict(v) for m,v in targets.items()},
            "rank1_copies_revealed":{m:dict(v) for m,v in counts.items()},
            "rank1_success_by_class":{m:dict(v) for m,v in split.items()},
            "examples":examples,
            "flags_hex":{m:bytes(v).hex() for m,v in flags.items()},
            "status":"ORIGINAL PHYSICAL OPENING LOCAL ONLY; NOT FULL GAME; NO HOLDOUT"}
    print("H514_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--players",type=int,choices=(4,5,6),required=True)
    p.add_argument("--start",type=int,required=True)
    p.add_argument("--games",type=int,default=500)
    a=p.parse_args()
    trial(a.players,a.start,a.games)
