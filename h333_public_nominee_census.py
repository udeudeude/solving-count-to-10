"""H333: legal public-history target-seat election, offline learned from original decks.

Primary 4/5/6 STANDARD. Trained from original private physical cards BEFORE new
test deals; a live public elector only accepts prior attributable one-card moves,
current target and a frozen numeric table. Never accesses actual other hands.
This experiment measures immediate PHASE-ZERO target claim opportunities, NOT
full-game victories. Nominee+private all-three monopoly is collision-free.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from random import Random
import argparse
import json
from math import comb
from game import deal
from standard_champions import champion_standard
from h317_six_rank_firewall import H317Opening

TRAIN_SEEDS={p:5330000000+p*1000000 for p in (4,5,6)}
TEST_SEEDS={p:(5431000000+p*1000000,5432000000+p*1000000) for p in (4,5,6)}
P=(4,5,6)
TRAIN_N=20000
TEST_N=10000
ALPHA_FEATURE=65
ALPHA_SEAT=100

@lru_cache(maxsize=3)
def opening(n):
    return H317Opening("duplicate_cyclic") if n==6 else champion_standard(n)

def first_public(physical,seed):
    n=len(physical)
    rng=Random(seed+10000000)
    moves=tuple((seat,opening(n)(tuple(hand),1,(),seat,rng))
                for seat,hand in enumerate(physical))
    assert all(v in physical[s] for s,v in moves)
    counts=Counter(v for _s,v in moves)
    t=1
    while t<=10 and counts[t]==1:t+=1
    return (1,moves,t)

def owned(physical,target):
    return tuple(hand.count(target) for hand in physical)

def phasezero(physical,seed):
    public=first_public(physical,seed)
    t=public[2]
    if t>10:return None
    spent=Counter(v for _s,v in public[1])
    assert spent[t] in (0,2,3)
    if spent[t]!=0:return None
    o=owned(physical,t)
    assert sum(o)==3
    return public,o

def train(n,count=TRAIN_N):
    """This OFFLINE training uses hidden labels only on PRETRAINING deals."""
    if n not in P or not 100<=count<=TRAIN_N:raise ValueError
    per_seat=defaultdict(Counter)
    per_rank_and_card=defaultdict(Counter)
    phase0=0
    for seed in range(TRAIN_SEEDS[n],TRAIN_SEEDS[n]+count):
        cards=deal(n,Random(seed))
        state=phasezero(cards,seed)
        if state is None:continue
        phase0+=1
        public,copies=state
        target=public[2]
        # If ANY seat holds all three, private monopoly guarantees the target
        # regardless of the publicly selected owner. Ignore as training signal.
        has_monopolist=max(copies)==3
        for seat,rank in public[1]:
            positive=int(copies[seat]>0 and not has_monopolist)
            per_seat[(target,seat)]["n"]+=1
            per_seat[(target,seat)]["positive"]+=positive
            per_rank_and_card[(target,seat,rank)]["n"]+=1
            per_rank_and_card[(target,seat,rank)]["positive"]+=positive
    assert phase0>100
    return {"n":n,"trained_deals":count,"trained_phasezero":phase0,
            "seat":{k:dict(v) for k,v in per_seat.items()},
            "seat_card":{k:dict(v) for k,v in per_rank_and_card.items()}}

def _rate(good,observed,prior,alpha):
    return (good+alpha*prior)/(observed+alpha)

def seat_prior(table,t,seat):
    c=table["seat"].get((t,seat),{})
    return _rate(c.get("positive",0),c.get("n",0),0.35,ALPHA_SEAT)

def score_public(table,t,seat,first_card):
    base=seat_prior(table,t,seat)
    c=table["seat_card"].get((t,seat,first_card),{})
    return _rate(c.get("positive",0),c.get("n",0),base,ALPHA_FEATURE)

def public_owner(public,n,table,mode):
    """LIVE: accepts ONLY public attributed moves, target and frozen table."""
    if table["n"]!=n or mode not in ("fixed","seat_prior","public_card"):
        raise ValueError("fixed owner/table mismatch")
    before,moves,target=public
    if before!=1 or not 1<=target<=10 or len(moves)!=n:
        raise ValueError("one complete first round required")
    if tuple(seat for seat,_rank in moves)!=tuple(range(n)):
        raise ValueError("public attribution malformed")
    fixed=target%n
    if mode=="fixed":return fixed
    if mode=="seat_prior":
        scores=[seat_prior(table,target,seat) for seat in range(n)]
    else:
        scores=[score_public(table,target,seat,rank)
                for seat,rank in moves]
    return max(range(n),key=lambda s:(scores[s],int(s==fixed),-s))

def exact_two_sided_p(a,b):
    total=a+b
    if not total:return 1.
    return min(1.,2*sum(comb(total,k) for k in range(min(a,b)+1))/2**total)

def validate(n,table,start,count=TEST_N):
    if n not in P or start not in TEST_SEEDS[n] or not 100<=count<=TEST_N:
        raise ValueError("not prospectively frozen new original holdouts")
    totals=Counter()
    witness={}
    for seed in range(start,start+count):
        cards=deal(n,Random(seed))
        assert Counter(v for h in cards for v in h)==Counter({v:3 for v in range(1,11)})
        public=first_public(cards,seed)
        target=public[2]
        totals["games"]+=1
        if target>10:
            totals["counted_ten_in_first_round"]+=1
            continue
        exposure=sum(v==target for _seat,v in public[1])
        assert exposure in (0,2,3)
        totals["phase_"+str(exposure)]+=1
        if exposure!=0:continue
        owners=owned(cards,target)
        monopolist=max(owners)==3
        # This hidden occupancy is used ONLY for OFFLINE evaluation.
        assert sum(owners)==3
        if monopolist: totals["private_triple"]+=1
        nominees={m:public_owner(public,n,table,m)
                  for m in ("fixed","seat_prior","public_card")}
        assert nominees["fixed"]==target%n
        # Legal live claims iff the elected player's OWN target card is
        # available, or another player independently has all 3 privately.
        success={m: int(monopolist or owners[s]>0) for m,s in nominees.items()}
        for name,hit in success.items():
            totals[name+"_claims"]+=hit
        for mode in ("seat_prior","public_card"):
            totals[mode+"_different_owner"]+=int(nominees[mode]!=nominees["fixed"])
            if success[mode] and not success["fixed"]:
                totals[mode+"_rescues"]+=1
                witness.setdefault(mode+"_rescue",seed)
            if success["fixed"] and not success[mode]:
                totals[mode+"_regressions"]+=1
                witness.setdefault(mode+"_regression",seed)
            totals[mode+"_p_"+str(nominees[mode])]+=1
            # Calling election twice tests deterministic pure-public decisions.
            assert nominees[mode]==public_owner(public,n,table,mode)
        totals["phase_zero"]+=1
    return {"players":n,"start":start,"games":count,"training_start":TRAIN_SEEDS[n],
            "training_games":table["trained_deals"],
            "actual_original_private_test_deals_not_training":True,
            "full_game_wins":False,"public_owner_uses_only_public_history":True,
            "totals":dict(sorted(totals.items())),
            "paired_p":{mode:exact_two_sided_p(
                totals[mode+"_rescues"],totals[mode+"_regressions"])
                for mode in ("seat_prior","public_card")},
            "witness_seeds":witness}

def main(train_n=TRAIN_N,test_n=TEST_N):
    if not 100<=train_n<=TRAIN_N or not 100<=test_n<=TEST_N:raise ValueError
    for n in P:
        table=train(n,train_n)
        print("H333_OFFLINE_TRAINED",n,table["trained_phasezero"],flush=True)
        for start in TEST_SEEDS[n]:
            result=validate(n,table,start,test_n)
            print("H333_NEW_ORIGINAL "+json.dumps(result,sort_keys=True),flush=True)

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--train",type=int,default=TRAIN_N)
    ap.add_argument("--test",type=int,default=TEST_N)
    a=ap.parse_args()
    main(a.train,a.test)
