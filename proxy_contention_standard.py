"""H103: false-positive contention audit for primary 4/5/6 STANDARD.

FULL INFORMATION IS FOR THE OUTSIDE OBSERVER ONLY. Real game decisions use
the previously verified private champion; oracle support is never a policy
input. Tests the quality of H100's target-in-own-hand proxy.
"""
from collections import Counter
from fractions import Fraction
from random import Random
import argparse
from game import deal,play
from standard_champions import champion_standard
from terminal_cut_balance_standard import CUT_ROUNDS,state_from_prefix
from last_opening_rescue_standard import evaluate_replacement
from rescuer_set_geometry_standard import all_single_rescuers
from final_round_reservation import independent_replay

def proxy_contenders(pre,target,old,shown):
    """H100-assist candidates BEFORE the private/public hash permission."""
    if any(shown[v]>=3 for v in range(target,11)):
        return ()
    return tuple(p for p,hand in enumerate(pre)
                 if target in hand and old[p]!=target and
                 (old[p]<target or shown[old[p]]<2))

def proxy_labels(contenders,support,target):
    """OFFLINE hidden oracle labels, never available to an actual player."""
    true=tuple(p for p in contenders if target in support.get(p,()))
    false=tuple(p for p in contenders if p not in true)
    assert len(true)+len(false)==len(contenders)
    return true,false

def correct_singleton_probability(k,false,q):
    """Idealized Bernoulli chance of one true, zero false attempts."""
    q=Fraction(q)
    if (not isinstance(k,int) or not isinstance(false,int) or
        k<0 or false<0 or not 0<=q<=1):
        raise ValueError("invalid contender counts or probability")
    if k==0:return Fraction(0)
    return k*q*(1-q)**(k+false-1)

def cohort(players,start,n,audit=12):
    if players not in (4,5,6) or n<2:
        raise ValueError("primary STANDARD only")
    cut=CUT_ROUNDS[players]
    policy=champion_standard(players)
    counts=Counter();first={}
    p_half=p_nominal=Fraction(0)
    for i in range(n):
        seed=start+i
        hands=deal(players,Random(seed))
        won,hist=play(hands,policy,Random(seed+10_000_000),
                      trace=True,cards_per_turn=1)
        counts["deals"]+=1;counts["wins"]+=won
        if i<audit:
            assert (independent_replay(hands,hist)>10)==won
            for r,(_t,moves,_a) in enumerate(hist):
                assert tuple(p for p,_v in moves)==tuple(
                    p for p,h in enumerate(hands) if len(h)>r)
        if won:continue
        pre,target=state_from_prefix(hands,hist[:cut-1])
        old=tuple(v for _,v in hist[cut-1][1])
        shown=Counter(v for _t,moves,_a in hist[:cut-1] for _p,v in moves)
        if evaluate_replacement(pre,target,old):
            counts["old_omnisciently_winnable"]+=1
            continue
        support=all_single_rescuers(pre,target,old)
        if not support:
            counts["no_single_rescue"]+=1
            continue
        counts["one_seat_rescuable"]+=1
        contenders=proxy_contenders(pre,target,old,shown)
        true,false=proxy_labels(contenders,support,target)
        k,m=len(true),len(false)
        counts["proxy_candidates"]+=k+m
        counts["true_candidates"]+=k
        counts["false_candidates"]+=m
        counts["any_true_proxy"]+=bool(k)
        counts["zero_true_proxy"]+=not bool(k)
        counts["multi_true_proxy"]+=(k>=2)
        counts["any_false_proxy"]+=bool(m)
        counts["class_"+str((k,m))]+=1
        if k>0:
            p_half+=correct_singleton_probability(k,m,Fraction(1,2))
            p_nominal+=correct_singleton_probability(k,m,Fraction(1,players))
        if not k:
            first.setdefault("no_correct_assist",
                             (seed,target,old,support,contenders))
        elif m:
            first.setdefault("false_positive",
                             (seed,target,old,support,contenders))
        else:
            first.setdefault("clean_proxy",
                             (seed,target,old,support,contenders))
        if i<audit:
            for seat in true:
                trial=list(old);trial[seat]=target
                assert evaluate_replacement(pre,target,trial)
            for seat in false:
                trial=list(old);trial[seat]=target
                assert not evaluate_replacement(pre,target,trial)
    assert counts["deals"]==(counts["wins"]+
            counts["old_omnisciently_winnable"]+
            counts["no_single_rescue"]+counts["one_seat_rescuable"])
    assert counts["any_true_proxy"]+counts["zero_true_proxy"]==counts["one_seat_rescuable"]
    assert counts["proxy_candidates"]==counts["true_candidates"]+counts["false_candidates"]
    total=counts["one_seat_rescuable"]
    print("H103_PROXY_CONTENTION",players,start,n,"counts",dict(counts),
          "idealized_correct_singleton_fraction_all_rescue_deals",
          {"q_half":str(p_half/total) if total else "N/A",
           "q_nominal":str(p_nominal/total) if total else "N/A"},
          "first_witnesses",first,flush=True)
    return counts,(p_half,p_nominal),first

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(4,5,6))
    p.add_argument("start",type=int)
    p.add_argument("n",type=int)
    p.add_argument("--audit",type=int,default=12)
    a=p.parse_args()
    cohort(a.players,a.start,a.n,a.audit)
