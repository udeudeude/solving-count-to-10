"""H201: unusual public SIX seat-update orders, still simultaneous physical play.

The new fourth-round plan explores the same five deterministic codebook starts
under FOUR hypothetical coordinate-ascent orderings. No real opponent's hand
is ever provided to a seat's actual action. No postdeal communication.
"""
import argparse
from dataclasses import dataclass
from math import comb,sqrt
from random import Random

from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from game import deal,play
from h196_bidirectional_six import H196BidirectionalSix
from standard_champions import pre_h191_standard


@dataclass(frozen=True)
class H201InterleavedSix:
    cap: int = 10000

    def __post_init__(self):
        if self.cap != 10000:
            raise ValueError("H201 frozen 10,000-original-world cap")

    def __call__(self,hand,target,history,seat,rng):
        if len(history)!=3 or len(hand)!=2:
            return pre_h191_standard(6)(hand,target,history,seat,rng)
        tables,_mass,_stats=exact_public_team_plan_six(
            tuple(history),self.cap,2,"best_four","h116","initial","portfolio")
        if not tables:
            return pre_h191_standard(6)(hand,target,history,seat,rng)
        pair=tuple(sorted(hand))
        if pair not in tables[seat]:
            raise AssertionError(("H201 missing physically possible own pair",seat,pair))
        move=tables[seat][pair]
        if move not in hand:
            raise AssertionError("H201 attempted an absent card")
        return move


def paired_p(rescue,regression):
    if min(rescue,regression)<0:
        raise ValueError("negative paired discordance")
    n=rescue+regression
    if not n:return 1.0
    return min(1.0,2*sum(comb(n,k) for k in range(min(rescue,regression)+1))/2**n)


def cohort(start,count=400,audit=12):
    if start not in (1080600000,1081600000) or count!=400:
        raise ValueError("H201 prospectively frozen two independent n400 SIX blocks")
    if not 0<=audit<=count:
        raise ValueError("invalid independent audit count")
    policies={"h126":pre_h191_standard(6),"h196":H196BidirectionalSix(),
              "h201":H201InterleavedSix()}
    wins={name:0 for name in policies}
    pair={base:[0,0] for base in ("h126","h196")}
    public_eligible=0
    strict_gain=0
    score_gain=0.0
    changes=0
    witnesses={}
    for i in range(count):
        seed=start+i
        physical=deal(6,Random(seed))
        assert tuple(map(len,physical))==(5,)*6
        outcomes={}
        histories={}
        for name,policy in policies.items():
            outcomes[name],histories[name]=play(physical,policy,
                Random(seed+10000000),trace=True,cards_per_turn=1)
            wins[name]+=outcomes[name]
        assert histories["h126"][:3]==histories["h196"][:3]==histories["h201"][:3]
        for name in histories:
            if i<audit or histories[name]!=histories["h126"]:
                assert (independent_replay(physical,histories[name])>10)==outcomes[name]
                assert all(tuple(p for p,_ in moves)==tuple(range(6))
                           for _before,moves,_after in histories[name])
        changes+=int(histories["h196"]!=histories["h201"])
        for base in pair:
            if outcomes["h201"] and not outcomes[base]:
                pair[base][0]+=1
                witnesses.setdefault((base,"rescue"),seed)
            elif outcomes[base] and not outcomes["h201"]:
                pair[base][1]+=1
                witnesses.setdefault((base,"regression"),seed)
        if len(histories["h126"])>3:
            prefix=tuple(histories["h126"][:3])
            t2,m2,s2=exact_public_team_plan_six(
                prefix,10000,2,"best","h116","initial","portfolio")
            t4,m4,s4=exact_public_team_plan_six(
                prefix,10000,2,"best_four","h116","initial","portfolio")
            assert bool(t2)==bool(t4)
            assert m2==m4
            if t4:
                assert s4[2]>=s2[2],(seed,s2,s4)
                public_eligible+=1
                strict_gain+=int(s4[2]>s2[2])
                score_gain+=(s4[2]-s2[2])/m4
                if i<audit:
                    remaining=[list(h) for h in physical]
                    for _before,moves,_after in prefix:
                        for seat,value in moves:remaining[seat].remove(value)
                    for seat,hand in enumerate(remaining):
                        own=tuple(sorted(hand))
                        assert own in t2[seat] and own in t4[seat]
                        assert dict(histories["h201"][3][1])[seat]==t4[seat][own]
        if (i+1)%100==0:
            print("H201_PROGRESS",start,i+1,"wins",wins,flush=True)
    details={base:{"rescues":v[0],"regressions":v[1],
                   "exact_p":paired_p(*v),
                   "difference_pp":100*(v[0]-v[1])/count}
             for base,v in pair.items()}
    print("H201_COMPLETE",start,count,"wins",wins,
          "eligible",public_eligible,"strict_best_four",strict_gain,
          "mean_exact_gain_over_all_deals_pp",100*score_gain/count,
          "histories_changed_vs_h196",changes,
          "paired",details,"witnesses",{str(k):v for k,v in witnesses.items()},
          flush=True)
    return wins,details


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("start",type=int,choices=(1080600000,1081600000))
    parser.add_argument("count",type=int,choices=(400,))
    a=parser.parse_args()
    cohort(a.start,a.count)
