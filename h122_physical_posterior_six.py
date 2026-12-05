"""H122 corrected PHYSICAL posterior six-player common team planning.

Unlike H117/H120 historical experiments, this uses the actual INITIAL
30-card deal likelihood conditional on observed rank-dependent decisions.
Legacy runs remain reproducible through weighting='legacy' (the default).
Every live decision sees own hand, target and public attributable plays only.
"""
from collections import Counter
from dataclasses import dataclass
from math import sqrt
from random import Random

from exact_belief import prior_play_compatible
from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from game import deal, play
from h120_signal_six import H120SignalOpening
from last_copy_shield_standard import paired
from standard_champions import champion_standard


@dataclass(frozen=True)
class CorrectedTeamSix:
    cap: int = 2000
    signal: bool = False
    passes: int = 2

    def __post_init__(self):
        if self.cap not in (100, 2000, 10000) or self.passes not in (1,2,3):
            raise ValueError("unregistered corrected SIX exact complexity")

    def __call__(self, hand, target, history, player, rng):
        reference = (H120SignalOpening() if self.signal else
                     champion_standard(6))
        original = reference(hand,target,history,player,rng)
        if len(history) != 3 or len(hand) != 2:
            return original
        tables,mass,stats = exact_public_team_plan_six(
            tuple(history),self.cap,self.passes,"forward",
            "signal" if self.signal else "h116","initial")
        if not tables:
            return original
        pair = tuple(sorted(hand))
        if pair not in tables[player]:
            raise AssertionError(("H122 physical posterior excludes true pair",
                                  player,pair))
        move = tables[player][pair]
        if move not in hand:
            raise AssertionError("H122 exact action absent from own hand")
        return move


def policies():
    return {
        "h116": champion_standard(6),
        "correct_unsignaled_2000": CorrectedTeamSix(2000,False),
        "correct_unsignaled_10000": CorrectedTeamSix(10000,False),
        "signal_only": H120SignalOpening(),
        "correct_signaled_2000": CorrectedTeamSix(2000,True),
        "correct_signaled_10000": CorrectedTeamSix(10000,True),
    }


def cohort(start,n,audit=20):
    if n<2:raise ValueError("two or more physical deals required")
    arms=policies()
    outcomes={k:bytearray(n) for k in arms}
    stats=Counter()
    examples={}
    rb={2000:[],10000:[]}
    for i in range(n):
        seed=start+i
        physical=deal(6,Random(seed))
        traces={}
        for name, policy in arms.items():
            won,trace=play(physical,policy,Random(seed+10_000_000),
                           trace=True,cards_per_turn=1)
            outcomes[name][i]=won
            traces[name]=trace
            if i<audit or (name!="h116" and trace!=traces["h116"]):
                assert (independent_replay(physical,trace)>10)==won,(seed,name)
                assert all(tuple(p for p,v in moves)==tuple(range(6))
                           for before,moves,after in trace),(seed,name)
        old,sig=traces["h116"],traces["signal_only"]
        assert old[:2]==sig[:2],seed
        for cap in (2000,10000):
            assert traces["correct_unsignaled_"+str(cap)][:3]==old[:3]
            assert traces["correct_signaled_"+str(cap)][:3]==sig[:3]
        if len(old)>=3:
            assert len(sig)>=3 and old[2][2]==sig[2][2],seed
            first=dict(old[2][1])
            second=dict(sig[2][1])
            changed=[p for p in range(6) if first[p]!=second[p]]
            if changed:
                stats["signal_changed_deals"]+=1
                stats["signal_changed_seats"]+=len(changed)
                examples.setdefault("signal",seed)
                assert all(first[p]<old[2][0] and second[p]<old[2][0]
                           for p in changed),(seed,changed)
        for name in arms:
            if name=="h116":continue
            if outcomes[name][i] and not outcomes["h116"][i]:
                examples.setdefault((name,"rescue"),seed)
            if outcomes["h116"][i] and not outcomes[name][i]:
                examples.setdefault((name,"regression"),seed)
        for cap in (2000,10000):
            gain=0.0
            if len(old)>3:
                public=tuple(old[:3])
                tables,mass,scores=exact_public_team_plan_six(
                    public,cap,2,"forward","h116","initial")
                if tables:
                    stats[("unsignaled_"+str(cap),"eligible")]+=1
                    stats[("unsignaled_"+str(cap),"flips")]+=scores[3]
                    stats[("unsignaled_"+str(cap),"improved_prefixes")]+=(scores[2]>scores[1])
                    gain=(scores[2]-scores[1])/mass
                    assert 0<=gain<=1,(seed,cap,gain)
                    if gain>0:examples.setdefault(("conditional_gain",cap),seed)
                if i<audit:
                    remaining=[list(h) for h in physical]
                    for before,moves,after in public:
                        for p,v in moves:remaining[p].remove(v)
                    for p in range(6):
                        pair=tuple(sorted(remaining[p]))
                        selfref=champion_standard(6)
                        assert prior_play_compatible(selfref,pair,public,p),(seed,p)
                        if tables:
                            assert pair in tables[p]
                            actions=dict(traces["correct_unsignaled_"+str(cap)][3][1])
                            assert actions[p]==tables[p][pair],(seed,p,cap)
            rb[cap].append(gain)
        if len(sig)>3:
            for cap in (2000,10000):
                tables,mass,scores=exact_public_team_plan_six(
                    tuple(sig[:3]),cap,2,"forward","signal","initial")
                if tables:
                    stats[("signaled_"+str(cap),"eligible")]+=1
                    stats[("signaled_"+str(cap),"flips")]+=scores[3]
                    stats[("signaled_"+str(cap),"improved_prefixes")]+=(scores[2]>scores[1])
                    assert scores[2]>=scores[1]
                    if i<audit:
                        remaining=[list(h) for h in physical]
                        for before,moves,after in sig[:3]:
                            for p,v in moves:remaining[p].remove(v)
                        for p in range(6):
                            pair=tuple(sorted(remaining[p]))
                            assert prior_play_compatible(H120SignalOpening(),pair,sig[:3],p)
                            assert pair in tables[p]
                            actions=dict(traces["correct_signaled_"+str(cap)][3][1])
                            assert actions[p]==tables[p][pair],(seed,p,cap)
        if (i+1)%100==0:
            print("H122_PROGRESS",start,i+1,
                  {k:sum(v) for k,v in outcomes.items()},flush=True)
    print("H122_SIX",start,n,"wins",{k:sum(v) for k,v in outcomes.items()},
          "metrics",{str(k):v for k,v in stats.items()},
          "witnesses",{str(k):v for k,v in examples.items()},flush=True)
    for name in arms:
        if name=="h116":continue
        r,l,d,h=paired(outcomes[name],outcomes["h116"])
        print("H122_PAIRED",start,name,"vs H116","rescues",r,
              "regressions",l,"delta_pp",round(d,6),
              "half95_pp",round(h,6),flush=True)
    for cap in (2000,10000):
        a,b=("correct_signaled_"+str(cap),"correct_unsignaled_"+str(cap))
        r,l,d,h=paired(outcomes[a],outcomes[b])
        print("H122_SIGNAL_ABLATION",start,cap,"rescues",r,
              "regressions",l,"delta_pp",round(d,6),
              "half95_pp",round(h,6),flush=True)
        values=rb[cap]
        mean=sum(values)/n
        variance=sum((v-mean)**2 for v in values)/(n-1)
        half=1.96*sqrt(variance/n)
        print("H122_RAO_BLACKWELL",start,cap,
              "mean_conditional_gain_pp",round(100*mean,8),
              "half95_pp",round(100*half,8),
              "strict_positive_prefixes",sum(v>0 for v in values),
              flush=True)
    return outcomes


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=20)
    a=p.parse_args()
    cohort(a.start,a.count,a.audit)
