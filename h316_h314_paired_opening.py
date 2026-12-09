"""Reproduce H316 vs H314 on EXACTLY matched original 30-card opening deals.

Independent from terminal Bayesian solver. All hands used here are held by an
OFFLINE auditor; playable actions are called separately on each seat's own
hand and predeal public charter, never with opponents' actual cards.
H314 and H316 are both fully legal OPENING actions; outcomes below are NOT wins.
"""
import argparse
import json
from collections import Counter
from random import Random
from game import deal
from h314_six_collision_firewall import H314Opening
from h316_protected_rank_charters import opening

def run(start=2815160000, games=50000):
    if not 2<=games<=200000:raise ValueError("diagnostic sample size")
    totals=Counter()
    witnesses={}
    for offset in range(games):
        seed=start+offset
        hands=deal(6,Random(seed))
        new=opening(6,hands,"duplicate_cyclic")
        a=new["future_triple"]
        totals["h316_future_triple"]+=a
        totals["h316_unique1"]+=new["unique1"]
        for mode in ("low","high"):
            cards=[H314Opening(mode)(hand,1,(),seat,Random(0))
                   for seat,hand in enumerate(hands)]
            c=Counter(cards)
            b=int(any(c[r]==3 for r in range(2,11)))
            totals["h314_"+mode+"_future_triple"]+=b
            totals["h314_"+mode+"_unique1"]+=int(c[1]==1)
            totals[(mode,a,b)]+=1
            if a!=b:witnesses.setdefault((mode,a,b),seed)
        if (offset+1)%25000==0:
            print("H316_PAIRED_PROGRESS",start,offset+1,flush=True)
    result={"start":start,"games":games,"scope":"OPENING ONLY, no wins",
       "H316_future_triple":totals["h316_future_triple"],
       "H316_unique1":totals["h316_unique1"],
       "H314":{}}
    for mode in ("low","high"):
        result["H314"][mode]={
            "future_triple":totals["h314_"+mode+"_future_triple"],
            "unique1":totals["h314_"+mode+"_unique1"],
            "H316_no_H314_yes":totals[(mode,0,1)],
            "H316_yes_H314_no":totals[(mode,1,0)],
            "both_yes":totals[(mode,1,1)],
            "neither":totals[(mode,0,0)],
            "prevented_witness":witnesses.get((mode,0,1)),
            "induced_witness":witnesses.get((mode,1,0))}
    assert result["H316_future_triple"]==(
        result["H314"]["high"]["both_yes"]+
        result["H314"]["high"]["H316_yes_H314_no"])
    assert result["H316_unique1"]==result["H314"]["low"]["unique1"]==result["H314"]["high"]["unique1"]
    print("H316_H314_PAIRED "+json.dumps(result,sort_keys=True),flush=True)
    return result

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--start",type=int,default=2815160000)
    p.add_argument("--games",type=int,default=50000)
    a=p.parse_args()
    run(a.start,a.games)
