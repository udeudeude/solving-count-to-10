"""H489 independent second-source audit of original H488 complete-game records.

This source DOES NOT import game.py, h488, H476, H485 or their physical scorers.
It shares only immutable champion policies and reconstructs all rules, public
proxy coalition and oracle feasibility through independent code.
"""
import argparse
import json
from collections import Counter
from itertools import combinations
from math import comb
from pathlib import Path
from random import Random
from standard_champions import champion_standard

ARCHIVE = Path(__file__).with_name("H489_CAPTURED_H488_ORIGINAL_RECORDS.json")
LIMIT = {4:7,5:6,6:5}
CHECKPOINT = {4:6,5:4,6:3}
STARTS = {n:(20408900000+n*10000,20408901000+n*10000) for n in LIMIT}


def original_hand_redeal(n, seed):
    if n not in LIMIT: raise ValueError(n)
    deck=[]
    for v in range(1,11):
        deck += [v]*3
    Random(seed).shuffle(deck)
    hands=[deck[i::n] for i in range(n)]
    assert Counter(v for h in hands for v in h)==Counter({v:3 for v in range(1,11)})
    assert list(map(len,hands))==([8,8,7,7] if n==4 else [30//n]*n)
    return hands


def independent_public_cut(n, history):
    """Reconstruct signed hypergraph calculation; no H487 or H488 imports."""
    if n not in (5,6):
        raise ValueError(n)
    spent={seat:0 for seat in range(n)}
    for _, row, _ in history:
        for seat, v in row:
            if v == 10:
                spent[seat]+=1
    q=[1/(1+2*spent[i]) for i in range(n)]
    groups=[(tuple(j for j in range(n) if j in indices),
             q[indices[0]]*q[indices[1]]*
             (q[indices[2]] if len(indices)==3 else 1))
            for sz in (2,3) for indices in combinations(range(n),sz)]
    best=(-1e100,-1000,-1000)
    group=None
    for mask in range(2**(n-1)):
        eager={0}|{j for j in range(1,n) if mask & (1<<(j-1))}
        gain=0
        for indices,weight in groups:
            membership=sum(j in eager for j in indices)
            if 0<membership<len(indices):
                gain+=weight
        rank=(gain,-abs(len(eager)-n/2),-mask)
        if rank>best:
            best,group=rank,frozenset(eager)
    return group


def independently_simulate(original,n,seed,arm):
    if arm not in ("champion","proxy","balanced"):
        raise ValueError(arm)
    if n==4 and arm!="champion":
        raise ValueError("FOUR has no H487 two-row cut")
    remain=[list(h) for h in original]
    champ=champion_standard(n)
    history=[]
    target=1
    rng=Random(seed+10000000)
    while target<=10 and len(history)<LIMIT[n]:
        row=[]
        for j,h in enumerate(remain):
            assert h, (n,seed,j)
            if (arm!="champion" and len(history)==CHECKPOINT[n]
                and target==10):
                eager=(independent_public_cut(n,history) if arm=="proxy" else
                       frozenset(range(n//2)))
                v=10 if (j in eager and 10 in h) else min(h)
            elif (arm!="champion" and len(history)>CHECKPOINT[n]
                  and len(h)==1):
                v=h[0]
            else:
                v=champ(tuple(h),target,tuple(history),j,rng)
            assert isinstance(v,int) and v in h, (n,seed,arm,j,v)
            row.append((j,v))
        for j,v in row:
            remain[j].remove(v)
        counts=Counter(v for _,v in row)
        old=target
        while counts[target]==1:
            target+=1
        history.append((old,tuple(row),target))
    won=target>10
    if not won:
        assert len(history)==LIMIT[n]
    return int(won),tuple(history)


def independent_terminal10_formula(remaining,n):
    """A different mathematical check from H488's exhaustive action search."""
    c=[h.count(10) for h in remaining]
    assert sum(c)<=3 and n in LIMIT
    if n in (5,6):
        assert all(len(h)==2 for h in remaining)
        return sum(c)>0
    assert list(map(len,remaining))==[2,2,1,1]
    if not sum(c) or c[2]+c[3]==2:
        return False
    if c[2]+c[3]==1 and (c[0]==2 or c[1]==2):
        return False
    return True


def independent_p(a,b):
    t=a+b
    return min(1.,2*sum(comb(t,i) for i in range(min(a,b)+1))/2**t) if t else 1.


def audit(record, limit=None):
    n,start,games=(record[x] for x in ("n","start","games"))
    if n not in LIMIT or start not in STARTS[n] or not 2<=games<=300:
        raise ValueError("original H488 block only")
    if limit is not None:
        games=min(games,limit)
    arms=("champion",) if n==4 else ("champion","balanced","proxy")
    observed={a: bytearray(games) for a in arms}
    ceilings=bytearray(games)
    opportunities=bytearray(games)
    counts=Counter()
    for index in range(games):
        seed=start+index
        hands=original_hand_redeal(n,seed)
        history={}
        for name in arms:
            win,rows=independently_simulate(hands,n,seed,name)
            observed[name][index]=win
            history[name]=rows
        main=history["champion"]
        for name in arms[1:]:
            assert main[:min(CHECKPOINT[n],len(main),len(history[name]))] == (
                   history[name][:min(CHECKPOINT[n],len(main),len(history[name]))])
        ceilings[index]=observed["champion"][index]
        if len(main)>CHECKPOINT[n] and main[CHECKPOINT[n]][0]==10:
            opportunities[index]=1
            counts["public_target10"]+=1
            live=[list(hand) for hand in hands]
            for _,row,_ in main[:CHECKPOINT[n]]:
                for j,v in row:
                    live[j].remove(v)
            best=independent_terminal10_formula(live,n)
            ceilings[index]=int(best)
            assert best or not observed["champion"][index]
            counts["terminal10_heroic_oracle_win"]+=int(best)
            counts["terminal10_champion_win"]+=observed["champion"][index]
            counts["terminal10_champion_repairable_loss"]+=int(
                best and not observed["champion"][index])
            c=[h.count(10) for h in live]
            counts["ten_remaining_"+str(sum(c))]+=1
            counts["ten_holders_"+str(sum(v>0 for v in c))]+=1
            if n in (5,6):
                eager=independent_public_cut(n,main[:CHECKPOINT[n]])
                old=frozenset(range(n//2))
                counts["proxy_cut_differs_from_balanced"]+=int(
                    eager not in (old,frozenset(range(n))-old))
                spent=sum(v==10 for _,row,_ in main[:CHECKPOINT[n]]
                          for _,v in row)
                counts["prior_public_tens_"+str(spent)]+=1
        for name in arms:
            raw=bytes.fromhex(record["flags_hex"][name])
            assert len(raw)==record["games"] and raw[index]==observed[name][index], (
                   n,start,index,name,"bad original winner")
        assert bytes.fromhex(record["oracle_hex"])[index]==ceilings[index]
        assert bytes.fromhex(record["opportunities_hex"])[index]==opportunities[index]
    if limit is None:
        assert {k:sum(v) for k,v in observed.items()}==record["wins"]
        assert sum(ceilings)==record["max_fixed_prefix_terminal10_oracle_wins"]
        assert sum(opportunities)==record["opportunities"]
        # Original omits zero-valued counters while this second implementation
        # records zero explicitly for its core opportunity subtotal.
        assert {k:v for k,v in counts.items() if v}==record["counts"]
        for arm in arms[1:]:
            res=sum(a and not b for a,b in zip(observed[arm],observed["champion"]))
            reg=sum(b and not a for a,b in zip(observed[arm],observed["champion"]))
            source=record["against_champion"][arm]
            assert (res,reg,independent_p(res,reg))==(source["rescues"],
                   source["regressions"],source["p"])
    return {"n":n,"start":start,"verified":games,
            "wins":{k:sum(v) for k,v in observed.items()},
            "oracle":sum(ceilings),"opportunities":sum(opportunities)}


def load_records():
    obj=json.loads(ARCHIVE.read_text())
    r=obj["records"]
    assert len(r)==6
    assert {(x["n"],x["start"]) for x in r}=={
        (n,start) for n in LIMIT for start in STARTS[n]}
    return r


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--players",type=int,required=True,choices=(4,5,6))
    p.add_argument("--start",type=int,required=True)
    args=p.parse_args()
    match=[r for r in load_records()
           if (r["n"],r["start"])==(args.players,args.start)]
    assert len(match)==1
    print("H489_INDEPENDENT_PHYSICAL_AUDIT "+json.dumps(
        audit(match[0]),sort_keys=True),flush=True)
