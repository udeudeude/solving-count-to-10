"""H158/H159 prospective independent FIVE and SIX STANDARD confirmations.

Both candidate opening and exact original physical-deal posterior are frozen.
No candidate is modified after observing holdout outcomes.
"""
import argparse
from math import comb,sqrt
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from h155_reserve_six import H155ReserveSix
from h156_reserve_five import H156ReserveFive
from standard_champions import champion_standard, pre_h156_five

def challenger(players):
    if players==5: return H156ReserveFive("reserve_pair_crowded",5000,2)
    if players==6: return H155ReserveSix("reserve_pair_crowded",10000,2)
    raise ValueError("FIVE/SIX STANDARD only")

def exact_paired_p(rescues,regressions):
    n=rescues+regressions
    if n==0:return 1.0
    return min(1.0,2*sum(comb(n,k) for k in
                        range(min(rescues,regressions)+1))/2**n)

def cohort(players,start,n,audit=40):
    if players not in (5,6) or n<2 or not 0<=audit<=n:
        raise ValueError("frozen five/six independent comparison")
    baseline=pre_h156_five() if players==5 else champion_standard(6)
    proposed=challenger(players)
    wins0=wins1=rescues=regressions=changed=0
    witnesses={}
    for i in range(n):
        seed=start+i
        hands=deal(players,Random(seed))
        assert tuple(map(len,hands))==(30//players,)*players
        a,ta=play(hands,baseline,Random(seed+10000000),trace=True,cards_per_turn=1)
        b,tb=play(hands,proposed,Random(seed+10000000),trace=True,cards_per_turn=1)
        wins0+=int(a);wins1+=int(b)
        changed+=int(ta!=tb)
        if b and not a:
            rescues+=1;witnesses.setdefault("first_rescue",seed)
        if a and not b:
            regressions+=1;witnesses.setdefault("first_regression",seed)
        if ta!=tb:witnesses.setdefault("first_changed",seed)
        if i<audit or ta!=tb:
            for won,trace in ((a,ta),(b,tb)):
                assert (independent_replay(hands,trace)>10)==won,(players,seed)
                for round_number,(_t,moves,_a) in enumerate(trace):
                    assert tuple(p for p,_v in moves)==tuple(
                        seat for seat,h in enumerate(hands)
                        if len(h)>round_number),(players,seed,round_number)
        if (i+1)%500==0:
            print("H158_H159_PROGRESS",players,start,i+1,
                  "champion",wins0,"reserve_corrected",wins1,flush=True)
    assert wins1-wins0==rescues-regressions
    delta=(rescues-regressions)/n
    variance=((rescues+regressions)/n-delta*delta)*n/(n-1)
    print("H158_H159_HOLDOUT",players,start,n,
          "champion_wins",wins0,"new_wins",wins1,
          "rescues",rescues,"regressions",regressions,
          "delta_pp",round(100*delta,6),
          "half95_pp",round(196*sqrt(variance/n),6),
          "exact_two_sided_p",round(exact_paired_p(rescues,regressions),12),
          "changed_games",changed,"witnesses",witnesses,flush=True)
    return wins0,wins1,rescues,regressions

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(5,6))
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=40)
    args=p.parse_args()
    cohort(args.players,args.start,args.count,args.audit)
