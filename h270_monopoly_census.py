"""H270 retrospective private-certificate census: FOUR/FIVE/SIX STANDARD.

Physical hands are inspected only AFTER complete original games, never by a
live policy. One-round substitutions with all other decisions frozen are
NOT additional victories or full-game counterfactuals.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from random import Random
import argparse,json
from game import deal,play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h266_public_nominator_census import public_nominees,counted_after
from h262_public_ten_mutex import PRIORITY_SEAT
from h270_certified_mutex_six import certified_action
from h267_rotate_next_mutex import mutex_action

CUT={4:5,5:3,6:2}
INITIAL={4:(8,8,7,7),5:(6,)*5,6:(5,)*6}
CAPS={4:(3,3,2,2),5:(3,)*5,6:(3,)*6}
SEEDS={4:(1891400000,1892400000),
       5:(1891500000,1892500000),
       6:(1891600000,1892600000)}
LIMITS={4:250,5:300,6:350}

def uniform_slot_probabilities(players,owner):
    """Unconditioned rank placements, NOT a posterior given observed play."""
    slots=[i for i,n in enumerate(CAPS[players]) for _ in range(n)]
    pairs=list(combinations(range(len(slots)),2))
    same=sum(slots[a]==slots[b] for a,b in pairs)
    outside=sum(slots[a]==slots[b]!=owner for a,b in pairs)
    return Fraction(same,len(pairs)),Fraction(outside,len(pairs))

def eligible(players,history):
    if len(history)<=CUT[players]:return False
    t=history[CUT[players]][0]
    if players==4 and t!=10:return False
    if players!=4 and not 2<=t<=10:return False
    return sum(v==t for _,moves,_ in history[:CUT[players]]
               for _,v in moves)==1

def owner(players,t,prefix):
    if players==4:return PRIORITY_SEAT
    return public_nominees(players,t,prefix)[
        "rotate_next" if players==5 else "least_future_exposed"]

def cohort(players,start,n=None):
    if players not in SEEDS or start not in SEEDS[players]:
        raise ValueError("unknown frozen H270 source cohort")
    n=LIMITS[players] if n is None else n
    if not 2<=n<=LIMITS[players]:
        raise ValueError("exceeded preregistered physical sample")
    counts=Counter(); examples={}
    for k in range(n):
        seed=start+k
        hands=deal(players,Random(seed))
        if tuple(map(len,hands))!=INITIAL[players]:
            raise AssertionError("wrong original hand sizes")
        won,history=play(hands,champion_standard(players),
                         Random(seed+10000000),trace=True,cards_per_turn=1)
        if (independent_replay(hands,history)>10)!=won:
            raise AssertionError(("physical replay mismatch",seed))
        counts["games"]+=1;counts["champion_wins"]+=int(won)
        if not eligible(players,history):continue
        cut=CUT[players]
        t,moves,_=history[cut]
        residual=[list(h) for h in hands]
        for _,played,_ in history[:cut]:
            for s,v in played:residual[s].remove(v)
        if tuple(map(len,residual))!=CAPS[players]:
            raise AssertionError("wrong third-last geometry")
        if sum(h.count(t) for h in residual)!=2:
            raise AssertionError("wrong public target multiplicity")
        if tuple(s for s,v in moves)!=tuple(range(players)):
            raise AssertionError("attribution violated")
        who=owner(players,t,history[:cut])
        def actions(mode):
            if mode=="base":
                return tuple((s,mutex_action(residual[s],v,s,who,t))
                             for s,v in moves)
            return tuple((s,certified_action(residual[s],v,s,who,t,mode))
                         for s,v in moves)
        base=actions("base")
        counts["triggers"]+=1
        counts["owner_vacant"]+=int(t not in residual[who])
        double=any(s!=who and h.count(t)==2
                   for s,h in enumerate(residual))
        counts["nonowner_double"]+=int(double)
        counts["nonowner_double_champion_defeat"]+=int(double and not won)
        counts["triggered_champion_defeats"]+=int(not won)
        if double:examples.setdefault("nonowner_double",seed)
        for mode in ("waiver","force"):
            candidate=actions(mode)
            if any(v not in residual[s] for s,v in candidate):
                raise AssertionError("nonphysical shadow action")
            new=sum(v==t for _,v in candidate)
            old=sum(v==t for _,v in base)
            if new>1 or new<old:
                raise AssertionError("certificate target collision/regression")
            counts[mode+"_new_unique_target"]+=int(new>old)
            counts[mode+"_new_target_on_source_loss"]+=int(new>old and not won)
            counts[mode+"_changed"]+=int(candidate!=base)
            counts[mode+"_immediate_progress"]+=int(
                counted_after(t,candidate)>counted_after(t,base))
            counts[mode+"_more_future_expenditure"]+=int(
                sum(v>t for _,v in candidate)>sum(v>t for _,v in base))
            counts[mode+"_less_future_expenditure"]+=int(
                sum(v>t for _,v in candidate)<sum(v>t for _,v in base))
            if new>old:examples.setdefault(mode+"_first_rescue_opportunity",seed)
        if (k+1)%100==0:
            print("H270_CENSUS_PROGRESS",players,start,k+1,flush=True)
    prior=uniform_slot_probabilities(players,PRIORITY_SEAT if players==4 else 0)
    out={"players":players,"start":start,"games":n,
         "counts":dict(sorted(counts.items())),
         "uniform_policy_blind_same":str(prior[0]),
         "uniform_policy_blind_nonowner":str(prior[1]),
         "examples":examples}
    print("H270_CENSUS_COMPLETE",json.dumps(out,sort_keys=True),flush=True)
    return out

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("players",type=int,choices=(4,5,6))
    ap.add_argument("start",type=int)
    ap.add_argument("games",type=int,nargs="?")
    args=ap.parse_args()
    cohort(args.players,args.start,args.games)
