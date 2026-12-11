"""Independent original physical H516 opening audit, no import of H516/H514."""
import argparse
import json
from collections import Counter
from pathlib import Path
from random import Random
from game import deal, play
from standard_champions import champion_standard
from h513_private_contention_thinning import closed_form_best

ARCHIVE = Path("H518_CAPTURED_H516_ORIGINAL_OPENINGS.json")
METRICS = ("through_one","through_two","through_three","first_row_public_rank_death")
MODES = ("champion","h513_private","h515_low","h515_high","rank12_low","rank12_high")

def choose(hands,n,seed,mode):
    if n not in (4,5,6) or mode not in MODES:
        raise ValueError("only standard 4/5/6")
    if mode=="champion":
        p=champion_standard(n)
        rng=Random(seed+10000000)
        return tuple((s,p(tuple(h),1,(),s,rng)) for s,h in enumerate(hands))
    if mode=="h513_private":
        rng=Random(seed+10000000+514013)
        q=closed_form_best(n)["optimal_q_one_copy"]
        return tuple((s,1 if (k:=h.count(1))>0 and
                      rng.random()<(q if k==1 else 1.)
                      else min(v for v in h if v!=1))
                     for s,h in enumerate(hands))
    first,second=(((0,),(1,2)) if n==4 else ((0,1),(2,3)))
    two=mode.startswith("rank12")
    high=mode.endswith("high")
    out=[]
    for s,h in enumerate(hands):
        if s in first and 1 in h:
            v=1
        elif two and s in second and 2 in h:
            v=2
        else:
            eligible=([v for v in h if v>=3] if two
                      else [v for v in h if v!=1])
            v=(max if high else min)(eligible or h)
        out.append((s,v))
    return tuple(out)

def physical(hands,moves):
    assert tuple(s for s,_ in moves)==tuple(range(len(hands)))
    counts=Counter()
    for seat,v in moves:
        assert v in hands[seat],("phantom",seat,v)
        counts[v]+=1
    t=1
    while t<=10 and counts[t]==1:
        t+=1
    return {"through_one":int(t>=2),"through_two":int(t>=3),
            "through_three":int(t>=4),
            "first_row_public_rank_death":int(any(
                counts[v]==3 for v in range(t,11)))}

def verify(cohort,games=None):
    n,start=cohort["players"],cohort["start"]
    games=cohort["games"] if games is None else games
    if n not in (4,5,6) or not 1<=games<=cohort["games"]:
        raise ValueError("invalid count")
    bits={}
    for m in MODES:
        bits[m]={}
        for k in METRICS:
            raw=bytes.fromhex(cohort["flags_hex"][m][k])
            assert len(raw)==cohort["games"] and set(raw)<={0,1}
            bits[m][k]=raw
    observed={m:Counter() for m in MODES}
    for i in range(games):
        seed=start+i
        hands=deal(n,Random(seed))
        assert tuple(map(len,hands))==((8,8,7,7) if n==4 else (30//n,)*n)
        assert Counter(x for h in hands for x in h)==Counter({
            v:3 for v in range(1,11)})
        for m in MODES:
            moves=choose(hands,n,seed,m)
            z=physical(hands,moves)
            for k in METRICS:
                assert bits[m][k][i]==z[k],(n,seed,m,k,bits[m][k][i],z[k])
                observed[m][k]+=z[k]
            if i==0:
                def once(hand,target,history,seat,rng):
                    return dict(moves)[seat] if not history else min(hand)
                _,trace=play(hands,once,Random(seed+70000),
                             cards_per_turn=1,trace=True)
                assert trace[0][1]==moves
                assert (trace[0][2]>=3)==bool(z["through_two"])
    if games==cohort["games"]:
        for m in MODES:
            for k in METRICS:
                assert observed[m][k]==cohort["first_row_metrics"][m][k]
    return {"players":n,"start":start,"games":games,
            "all_exact_source_bits_match":True,
            "reconstructed":{m:dict(c) for m,c in observed.items()}}

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--players",type=int,choices=(4,5,6),required=True)
    p.add_argument("--start",type=int,required=True)
    a=p.parse_args()
    archive=json.loads(ARCHIVE.read_text())
    cohort=next(c for c in archive["cohorts"]
                if (c["players"],c["start"])==(a.players,a.start))
    print("H518_INDEPENDENT_PASS "+json.dumps(verify(cohort),sort_keys=True),flush=True)
