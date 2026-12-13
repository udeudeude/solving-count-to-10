"""H629: one-nominee H314 low-filler ablation, with CORRECT changed-opening
original-physical-deal Bayesian SIX terminal. Genuine 5-round, 6-player,
30-card STANDARD. Earlier H345 proved the rank-one one-nominee geometry;
this tests a NEW legal full-game policy, not a new rank-one theorem.
"""
import argparse,json
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import comb
from random import Random
from game import deal,play
from standard_champions import champion_standard,pre_h191_standard,pre_h126_six
from exact_public_team_six import exact_public_team_plan_six
from exact_belief import prior_play_compatible
from final_round_reservation import independent_replay
from h314_six_collision_firewall import H314CoherentSix
from h348_single_nominee_safe_chart_six import H348CoherentSix

STARTS=(20636060000,20636160000)
GAMES=300
CAP=10000

@dataclass(frozen=True)
class H629Opening:
    def __call__(self,hand,target,history,seat,rng):
        if not hand or not 0<=seat<6:
            raise ValueError("six active seats and private physical hand required")
        if not history:
            if target!=1:raise AssertionError("first target is always one")
            copies=hand.count(1)
            if copies>=2 or (copies==1 and seat==0):
                return 1
            original=pre_h191_standard(6)(hand,target,history,seat,rng)
            if original!=1:
                return original
            return min(v for v in hand if v!=1)
        if len(history)<3:
            return pre_h191_standard(6)(hand,target,history,seat,rng)
        return pre_h126_six()(hand,target,history,seat,rng)

@lru_cache(maxsize=256)
def h629_plan(public):
    return exact_public_team_plan_six(tuple(public),CAP,2,"best",
                                      "h629_single_low","initial","portfolio")

@dataclass(frozen=True)
class H629CoherentSix:
    def __call__(self,hand,target,history,seat,rng):
        opening=H629Opening()
        if len(history)!=3 or len(hand)!=2:
            return opening(hand,target,history,seat,rng)
        tables,mass,stats=h629_plan(tuple(history))
        if not tables:
            return opening(hand,target,history,seat,rng)
        own=tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("H629 altered ORIGINAL posterior excludes real pair",seat,own))
        if not 0<=stats[1]<=stats[2]<=mass:
            raise AssertionError("H629 exact posterior optimization is inconsistent")
        action=tables[seat][own]
        assert action in hand
        return action

def exact_p(r,l):
    m=r+l
    return min(1.0,2*sum(comb(m,k) for k in range(min(r,l)+1))/2**m) if m else 1.0

def cohort(start,games=GAMES):
    if start not in STARTS or not 2<=games<=GAMES:
        raise ValueError("frozen untouched-from-training SIX development cohorts")
    policies={"H196":champion_standard(6),
              "H314_low":H314CoherentSix("low"),
              "H348_conserve":H348CoherentSix("conserve"),
              "H629":H629CoherentSix()}
    flags={k:bytearray() for k in policies}
    stats=Counter()
    witnesses={}
    for j in range(games):
        seed=start+j
        original=deal(6,Random(seed))
        assert tuple(map(len,original))==(5,)*6
        assert Counter(v for hand in original for v in hand)==Counter({v:3 for v in range(1,11)})
        histories={}
        for name,policy in policies.items():
            won,hist=play(original,policy,Random(seed+10000000),
                          cards_per_turn=1,trace=True)
            assert (independent_replay(original,hist)>10)==won
            assert len(hist)<=5 and (won or len(hist)==5)
            assert all(tuple(s for s,_ in row)==tuple(range(6))
                       for _t,row,_a in hist)
            flags[name].append(int(won))
            histories[name]=hist
            first=Counter(v for _s,v in hist[0][1])
            stats[name+":rank1_unique"]+=int(first[1]==1)
            stats[name+":rank1_collided"]+=int(first[1]>=2)
            stats[name+":rank1_extinct"]+=int(first[1]==3)
            stats[name+":future_rank_extinct"]+=int(any(first[k]==3 for k in range(2,11)))
            stats[name+":first_chain_through2"]+=int(hist[0][2]>=3)
        assert stats["H629:rank1_extinct"]==0
        old=histories["H314_low"][0][1]
        new=histories["H629"][0][1]
        differences=[s for s in range(6) if old[s][1]!=new[s][1]]
        assert all(s==3 and original[s].count(1)==1 and old[s][1]==1 and new[s][1]!=1
                   for s in differences),(seed,differences)
        stats["H629:nominee_3_changed"]+=int(bool(differences))
        for label in ("H196","H314_low","H348_conserve"):
            newer=flags["H629"][-1]
            incumbent=flags[label][-1]
            stats[label+":rescues"]+=int(newer and not incumbent)
            stats[label+":regressions"]+=int(incumbent and not newer)
            if newer and not incumbent:
                witnesses.setdefault(label+":rescue",seed)
            if incumbent and not newer:
                witnesses.setdefault(label+":regression",seed)
        hist=histories["H629"]
        if len(hist)>3 and hist[2][2]<=10:
            public=tuple(hist[:3])
            tables,mass,info=h629_plan(public)
            stats["H629:eligible_terminal"]+=int(bool(tables))
            stats["H629:capped"]+=int(not tables and info[0]>CAP)
            if tables:
                residual=[list(h) for h in original]
                for _t,moves,_a in public:
                    for s,v in moves:residual[s].remove(v)
                for s,hand in enumerate(residual):
                    own=tuple(sorted(hand))
                    assert prior_play_compatible(H629Opening(),own,public,s)
                    assert own in tables[s]
                    assert tables[s][own]==dict(hist[3][1])[s]
                stats["H629:strict_terminal_gain"]+=int(info[2]>info[1])
        if (j+1)%50==0:
            print("H629_PROGRESS",start,j+1,{k:sum(v) for k,v in flags.items()},flush=True)
    paired={}
    for label in ("H196","H314_low","H348_conserve"):
        r,l=stats[label+":rescues"],stats[label+":regressions"]
        paired[label]=dict(rescues=r,regressions=l,
                           exact_two_sided_p=exact_p(r,l),
                           delta_pp=100*(r-l)/games)
    report=dict(players=6,start=start,games=games,
                wins={k:sum(v) for k,v in flags.items()},
                paired_H629_vs=paired,stats=dict(stats),
                flags_hex={k:bytes(v).hex() for k,v in flags.items()},
                witnesses=witnesses,
                original_deck_independent_full_replay=True,
                posterior_reconditioned_on_new_opening=True,
                holdouts_used=False)
    print("H629_COMPLETE "+json.dumps(report,sort_keys=True),flush=True)
    return report

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--start",type=int,choices=STARTS,required=True)
    p.add_argument("--games",type=int,default=GAMES)
    a=p.parse_args()
    cohort(a.start,a.games)
