"""H221: frozen independent FOUR original complete-game holdout of H220."""
from math import sqrt
from random import Random
import argparse

from game import deal,play
from final_round_reservation import independent_replay
from h189_count_four import H189CountFour
from h220_coherent_guard_four import H220CoherentFour,h220_plan
from h202_zero_claim_rescue_standard import paired_p

SEEDS=(1431400000,1432400000)
COUNT=4000


def cohort(start,count=COUNT,audit=10):
    if start not in SEEDS or not 2<=count<=COUNT or not 0<=audit<=count:
        raise ValueError("H221 prospectively frozen FOUR blocks only")
    policies={"H189":H189CountFour("count_rotate_certificate",2),
              "H220":H220CoherentFour()}
    wins={name:bytearray(count) for name in policies}
    witnesses={}
    altered=0
    for k in range(count):
        seed=start+k
        hands=deal(4,Random(seed))
        if tuple(map(len,hands))!=(8,8,7,7):
            raise AssertionError("wrong original unequal hand sizes")
        transcripts={}
        for name,policy in policies.items():
            won,trace=play(hands,policy,Random(seed+10000000),
                           cards_per_turn=1,trace=True)
            wins[name][k]=int(won)
            transcripts[name]=trace
            if (independent_replay(hands,trace)>10)!=won:
                raise AssertionError(("original source replay mismatch",seed,name))
            for rnd,(_t,moves,_a) in enumerate(trace):
                if tuple(p for p,_v in moves)!=((0,1,2,3) if rnd<7 else (0,1)):
                    raise AssertionError(("wrong active seats",seed,name,rnd))
        altered+=int(transcripts["H189"][:6]!=transcripts["H220"][:6])
        if k<audit and len(transcripts["H220"])>6:
            public=transcripts["H220"][:6]
            tables,(nw,mass,old,new,_start)=h220_plan(public)
            if not nw or not 0<=old<=new<=mass:
                raise AssertionError(("incorrect changed-opening posterior",seed))
            left=[list(h) for h in hands]
            for _before,moves,_after in public:
                for seat,v in moves:left[seat].remove(v)
            for seat in (0,1):
                pair=tuple(sorted(left[seat]))
                if pair not in tables[seat] or dict(transcripts["H220"][6][1])[seat]!=tables[seat][pair]:
                    raise AssertionError(("not own posterior pair",seed,seat,pair))
        if wins["H220"][k] and not wins["H189"][k]:
            witnesses.setdefault("rescue",seed)
        if wins["H189"][k] and not wins["H220"][k]:
            witnesses.setdefault("regression",seed)
        if (k+1)%500==0:
            print("H221_PROGRESS",start,k+1,{n:sum(v) for n,v in wins.items()},flush=True)
    r=sum(int(b and not a) for a,b in zip(wins["H189"],wins["H220"]))
    l=sum(int(a and not b) for a,b in zip(wins["H189"],wins["H220"]))
    delta=(r-l)/count
    h=1.96*sqrt(max(0,(r+l)/count-delta**2)/count)
    print("H221_COMPLETE",start,count,"actual_wins",{n:sum(v) for n,v in wins.items()},
          "rescues",r,"regressions",l,"delta_pp",100*delta,
          "matched_approx_95_interval_pp",(100*(delta-h),100*(delta+h)),
          "exact_paired_p",paired_p(r,l),
          "changed_openings",altered,"witnesses",witnesses,flush=True)
    return wins


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int,choices=SEEDS)
    p.add_argument("count",nargs="?",type=int,default=COUNT)
    a=p.parse_args()
    cohort(a.start,a.count)
