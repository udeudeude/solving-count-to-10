"""H287 frozen matched OFFLINE calendar ablation, not a legal team policy."""
from collections import Counter
from math import comb
from random import Random
import argparse,json
from game import deal,play
from h287_rainbow_calendar import calendar,SIZES
SEEDS={4:(2030876100,2030976100),5:(2031876100,2031976100),6:(2032876100,2032976100)}
BLOCK=1000
def exact_p(r,l):
    n=r+l
    return min(1.,2*sum(comb(n,k) for k in range(min(r,l)+1))/(2**n)) if n else 1.
def cohort(players,start,n=BLOCK):
    if players not in SIZES or start not in SEEDS[players] or not 1<=n<=BLOCK:raise ValueError("unregistered offline block")
    stats=Counter();examples={}
    for k in range(n):
        seed=start+k
        h=deal(players,Random(seed))
        outcomes={}
        for name,two in (("single_anchor",False),("paired_anchor",True)):
            plan=calendar(h,force_two=two)
            if plan is None:
                assert two and any(row.count(1)==3 and row.count(2)==3 for row in h)
                outcomes[name]=False
                stats["concentrated_obstructions"]+=1
                continue
            def oracle(hand,target,history,s,rng):return plan[s][len(history)]
            won,trace=play(h,oracle,Random(0),trace=True,cards_per_turn=1)
            assert trace and trace[0][2]>=(3 if two else 2)
            assert all(len(set(v for _,v in moves))==len(moves) for _,moves,_after in trace)
            assert Counter(x for row in plan for x in row)==Counter({v:3 for v in range(1,11)})
            stats[name+"_wins"]+=int(won)
            stats[name+"_first_two_counted"]+=int(trace[0][2]>=3)
            outcomes[name]=won
        old,new=outcomes["single_anchor"],outcomes["paired_anchor"]
        if new and not old:stats["paired_rescues"]+=1;examples.setdefault("first_rescue",seed)
        if old and not new:stats["paired_regressions"]+=1;examples.setdefault("first_regression",seed)
        stats["deals"]+=1
    out={"tag":"H287_HINDSIGHT_ONLY_NOT_PLAYABLE","players":players,"start":start,"games":n,
         "counts":dict(sorted(stats.items())),"first_witnesses":examples,
         "paired_exact_p":exact_p(stats["paired_rescues"],stats["paired_regressions"])}
    print("H287_ABLATION "+json.dumps(out,sort_keys=True),flush=True)
    return out
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("players",type=int,choices=SEEDS);p.add_argument("start",type=int);p.add_argument("games",type=int,nargs="?",default=BLOCK)
    a=p.parse_args();cohort(a.players,a.start,a.games)
