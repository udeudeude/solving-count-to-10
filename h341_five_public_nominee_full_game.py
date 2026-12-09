"""H341: actual FIVE full-game trained PUBLIC nominee + private monopoly.

First round matches H216's CountCertificateCharter (and H333's FIVE training).
In round 2 the current needed rank is elected by frozen first-public-card
statistics when all 3 copies remain, or claimed by its sole surviving holder
when 2 copies were publicly spent. After 4 rounds, a new ORIGINAL 30-card
Bayesian posterior (physical multiplicities!) reconstructs the complete
H341 opening for EVERY hypothetical deal, not H216's altered likelihood.

Opponent real private cards are NEVER used by live actors; whole-deal
enumeration happens in publicly defined hypothetical posterior only.
"""
import argparse
import json
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import factorial, prod, comb
from random import Random

from exact_belief import candidate_pairs, prior_play_compatible
from exact_expectation import win_from_fourth
from final_round_reservation import independent_replay
from game import deal, play
from h186_count_certificate_standard import CountCertificateCharter
from h333_public_nominee_census import train, TRAIN_N, TRAIN_SEEDS, public_owner
from standard_champions import champion_standard

MODES=("public_card","seat_prior")
STARTS=(10411000000,10412000000)
N=220
MODE_BASE="count_rotate_certificate"
CAP=5000
PASSES=2


@lru_cache(maxsize=1)
def frozen_table():
    assert TRAIN_SEEDS[5]+TRAIN_N < min(STARTS)
    return train(5,TRAIN_N)


@dataclass(frozen=True)
class H341Opening:
    mode:str
    def __post_init__(self):
        if self.mode not in MODES:
            raise ValueError("mode frozen before prospective cohort")
    def __call__(self,hand,target,history,seat,rng):
        if not 0<=seat<5 or not hand:
            raise ValueError("FIVE own nonempty hand required")
        intended=CountCertificateCharter(5,MODE_BASE)(
            hand,target,history,seat,rng)
        if len(history)!=1 or target>10:
            return intended
        before,moves,t=history[0]
        if before!=1 or t!=target or tuple(s for s,_ in moves)!=(0,1,2,3,4):
            raise ValueError("public first round not attributable")
        spent=Counter(v for _seat,v in moves)[target]
        if spent not in (0,2,3):
            raise AssertionError("unreachable first-round target phase")
        if target not in hand or spent==3:
            return intended
        if spent==2:
            return target
        nominee=public_owner(history[0],5,frozen_table(),self.mode)
        if seat==nominee or hand.count(target)==3:
            return target
        if intended!=target:
            return intended
        alternative=[v for v in hand if v!=target]
        if not alternative:
            raise AssertionError("must have filler after one FIVE round")
        counts=Counter(hand)
        return min(alternative,key=lambda v:(v>=target,-counts[v],v))


@lru_cache(maxsize=120)
def plan(prefix,mode):
    prefix=tuple(prefix)
    if mode not in MODES or len(prefix)!=4 or any(
            tuple(s for s,_ in moves)!=(0,1,2,3,4)
            for _before,moves,_after in prefix):
        raise ValueError("FIVE full four-round public attributable cut")
    target=prefix[-1][2]
    used=Counter(v for _before,moves,_after in prefix for _,v in moves)
    remain=tuple(3-used[k] for k in range(1,11))
    if min(remain)<0 or sum(remain)!=10:
        raise ValueError("original physical residual 10 cards expected")
    if target>10 or any(remain[k-1]==0 for k in range(target,11)):
        return (),0,(0,0,0,0)
    possibilities=candidate_pairs(
        [k for k in range(1,11) for _ in range(remain[k-1])])
    reference=H341Opening(mode)
    earlier=[Counter(v for _b,moves,_a in prefix for s,v in moves if s==seat)
             for seat in range(5)]
    local=[]
    weights=[]
    for seat in range(5):
        types=[]
        den=[]
        for pair in possibilities:
            if not prior_play_compatible(reference,pair,prefix,seat):
                continue
            action=reference(pair,target,prefix,seat,Random(0))
            if action not in pair:
                raise AssertionError("H341 reference illegal hypothetical action")
            types.append((pair,pair.index(action)))
            den.append(prod(factorial(earlier[seat][k]+pair.count(k))
                            for k in range(1,11)))
        if not types:
            raise AssertionError("H341 original deal no compatible private hand")
        local.append(tuple(types));weights.append(tuple(den))

    @lru_cache(maxsize=None)
    def number_of_worlds(seat,left):
        if seat==5:
            return int(not any(left))
        ans=0
        for pair,_ in local[seat]:
            a,b=pair[0]-1,pair[1]-1
            if left[a]<(2 if a==b else 1) or left[b]<1:
                continue
            nxt=list(left);nxt[a]-=1;nxt[b]-=1
            ans+=number_of_worlds(seat+1,tuple(nxt))
        return ans

    nworlds=number_of_worlds(0,remain)
    if nworlds==0:
        raise AssertionError("no true FIVE initial physical world")
    if nworlds>CAP:
        return (),0,(nworlds,0,0,0)

    worlds=[]
    indices=[0]*5
    def enumerate_worlds(seat,left,denominator):
        if seat==5:
            if any(left): raise AssertionError("unallocated physical copies")
            numerator=6**10
            if numerator%denominator:
                raise AssertionError("nonintegral original physical likelihood")
            worlds.append((tuple(indices),numerator//denominator))
            return
        for ix,(pair,_pick) in enumerate(local[seat]):
            a,b=pair[0]-1,pair[1]-1
            if left[a]<(2 if a==b else 1) or left[b]<1:
                continue
            nxt=list(left);nxt[a]-=1;nxt[b]-=1
            indices[seat]=ix
            enumerate_worlds(seat+1,tuple(nxt),denominator*weights[seat][ix])
    enumerate_worlds(0,remain,1)
    assert len(worlds)==nworlds
    mass=sum(w for _indices,w in worlds)
    assert 0<mass<=factorial(30)//factorial(6)**5

    @lru_cache(maxsize=65536)
    def succeeds(actions):
        count=[0]*10
        for v in actions:count[v-1]+=1
        return int(win_from_fourth(target,tuple(count),remain))

    def choices(indices,tables):
        return tuple(local[s][indices[s]][0][tables[s][indices[s]]]
                     for s in range(5))
    def score(tables):
        return sum(w*succeeds(choices(indices,tables))
                   for indices,w in worlds)
    def start(name):
        if name=="reference":
            return [[old for _pair,old in arm] for arm in local]
        if name=="low":
            return [[0 for _pair,_old in arm] for arm in local]
        if name=="high":
            return [[1 for _pair,_old in arm] for arm in local]
        if name=="inverse":
            return [[1-old for _pair,old in arm] for arm in local]
        raise ValueError(name)
    def improve(tab,order):
        flips=0
        for _iteration in range(PASSES):
            changes=0
            for seat in order:
                gains=[0]*len(local[seat])
                for idxs,w in worlds:
                    idx=idxs[seat];pair,_old=local[seat][idx]
                    if pair[0]==pair[1]:
                        continue
                    current=list(choices(idxs,tab))
                    before=succeeds(tuple(current))
                    current[seat]=pair[1-tab[seat][idx]]
                    gains[idx]+=w*(succeeds(tuple(current))-before)
                for idx,gain in enumerate(gains):
                    if gain>0:
                        tab[seat][idx]=1-tab[seat][idx]
                        changes+=1
            flips+=changes
            if not changes:
                break
        return tab,flips

    base=start("reference")
    base_score=score(base)
    best_score=base_score
    best=base
    best_flips=0
    for name in ("reference","low","high","inverse"):
        for order in (tuple(range(5)),tuple(range(4,-1,-1))):
            trial,flips=improve(start(name),order)
            new_score=score(trial)
            if new_score>best_score:
                best_score=new_score
                best=trial
                best_flips=flips
    assert 0<=base_score<=best_score<=mass
    tables=tuple({pair:pair[best[seat][ix]]
                   for ix,(pair,_old) in enumerate(arm)}
                  for seat,arm in enumerate(local))
    return tables,mass,(nworlds,base_score,best_score,best_flips)


@dataclass(frozen=True)
class H341CoherentFive:
    mode:str
    def __post_init__(self):
        if self.mode not in MODES:
            raise ValueError("H341 mode not preregistered")
    def __call__(self,hand,target,history,seat,rng):
        opening=H341Opening(self.mode)
        if len(history)!=4 or len(hand)!=2:
            return opening(hand,target,history,seat,rng)
        tables,mass,info=plan(tuple(history),self.mode)
        if not tables:return opening(hand,target,history,seat,rng)
        own=tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("real private hand excluded by H341 original likelihood",seat,own))
        selected=tables[seat][own]
        if selected not in own:
            raise AssertionError("H341 illegally chose absent card")
        return selected


def exact_p(a,b):
    n=a+b
    return min(1.,2*sum(comb(n,k) for k in range(min(a,b)+1))/2**n) if n else 1.


def cohort(start,count=N):
    if start not in STARTS or not 2<=count<=N:
        raise ValueError("prospectively registered new FIVE original deals only")
    frozen_table()
    policies={"H216":champion_standard(5),
              "H341_card":H341CoherentFive("public_card"),
              "H341_seat":H341CoherentFive("seat_prior"),
              "H341_weak":H341Opening("public_card")}
    counters=Counter()
    witnesses={}
    for j in range(count):
        seed=start+j
        physical=deal(5,Random(seed))
        assert tuple(map(len,physical))==(6,)*5
        assert Counter(v for hand in physical for v in hand)==Counter(
            {k:3 for k in range(1,11)})
        wins={}
        traces={}
        for label,policy in policies.items():
            won,hist=play(physical,policy,Random(seed+10000000),
                          trace=True,cards_per_turn=1)
            wins[label]=won;traces[label]=hist
            assert won==(independent_replay(physical,hist)>10)
            assert all(tuple(s for s,_ in moves)==(0,1,2,3,4)
                       for _before,moves,_after in hist)
            assert len(hist)<=6
            counters[label+"_wins"]+=int(won)
        assert traces["H341_card"][0]==traces["H216"][0]
        assert traces["H341_card"][:4]==traces["H341_weak"][:4]
        counters["round2_changed_vs_H216"]+=int(traces["H341_card"][:2]!=traces["H216"][:2])
        if len(traces["H341_card"])>=2:
            target=traces["H341_card"][0][2]
            if target<=10:
                exposure=Counter(v for _s,v in traces["H341_card"][0][1])[target]
                assert exposure in (0,2,3)
                count=sum(v==target for _s,v in traces["H341_card"][1][1])
                if exposure in (0,2):
                    assert count<=1
                if exposure==2:
                    assert count==1
        for base in ("H216","H341_seat","H341_weak"):
            label="card_vs_"+base
            counters[label+"_rescue"]+=int(wins["H341_card"] and not wins[base])
            counters[label+"_regression"]+=int(wins[base] and not wins["H341_card"])
            if wins["H341_card"] and not wins[base]:
                witnesses.setdefault(label+"_rescue",seed)
            if wins[base] and not wins["H341_card"]:
                witnesses.setdefault(label+"_regression",seed)
        if len(traces["H341_card"])>4:
            public=traces["H341_card"][:4]
            tables,mass,info=plan(public,"public_card")
            counters["terminal_eligible"]+=int(bool(tables))
            if tables:
                counters["terminal_strict_improvement"]+=int(info[2]>info[1])
                remaining=[list(hand) for hand in physical]
                for _before,moves,_after in public:
                    for seat,rank in moves:
                        remaining[seat].remove(rank)
                for seat,hand in enumerate(remaining):
                    own=tuple(sorted(hand))
                    assert prior_play_compatible(H341Opening("public_card"),own,public,seat)
                    assert own in tables[seat]
                    assert dict(traces["H341_card"][4][1])[seat]==tables[seat][own]
        counters["games"]+=1
        if (j+1)%20==0:
            print("H341_PROGRESS",start,j+1,{k:v for k,v in counters.items()
                       if k.endswith("_wins")},flush=True)
    result={"players":5,"start":start,"games":count,
            "physical_original_replay":True,
            "changed_original_deck_terminal_posterior":True,
            "counts":dict(sorted(counters.items())),
            "paired_p":{base:exact_p(counters["card_vs_"+base+"_rescue"],
                                    counters["card_vs_"+base+"_regression"])
                        for base in ("H216","H341_seat","H341_weak")},
            "witnesses":witnesses}
    print("H341_COMPLETE",json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int,choices=STARTS)
    p.add_argument("games",type=int,nargs="?",default=N)
    a=p.parse_args()
    cohort(a.start,a.games)
