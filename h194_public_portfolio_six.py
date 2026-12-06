"""H194: public FIVE-start SIX endgame portfolio under the exact original prior.

Opening identical to independently confirmed H126. All fourth-round choices
are preagreed functions of own residual pair and attributable PUBLIC history.
No real opponents' hidden cards are observed.
"""
import argparse
from collections import Counter
from dataclasses import dataclass
from random import Random
from game import deal,play
from standard_champions import pre_h191_standard,pre_h126_six
from exact_public_team_six import exact_public_team_plan_six
from exact_belief import prior_play_compatible
from final_round_reservation import independent_replay
from last_copy_shield_standard import paired

@dataclass(frozen=True)
class H194PortfolioSix:
    cap:int=10000
    passes:int=2

    def __post_init__(self):
        if self.cap!=10000 or self.passes!=2:
            raise ValueError("H194 precommits to 10,000-world, two-pass portfolio")

    def __call__(self,hand,target,history,seat,rng):
        if len(history)!=3 or len(hand)!=2:
            return pre_h191_standard(6)(hand,target,history,seat,rng)
        tables,mass,stats=exact_public_team_plan_six(
            tuple(history),self.cap,self.passes,"forward",
            "h116","initial","portfolio")
        if not tables:
            return pre_h191_standard(6)(hand,target,history,seat,rng)
        own=tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("true own pair excluded from H194 physical prior",
                                  seat,own))
        move=tables[seat][own]
        if move not in hand:
            raise AssertionError("H194 selected a card not held")
        return move

def cohort(start,count,audit=5):
    if count<2 or not 0<=audit<=count:
        raise ValueError("at least two original physical deals required")
    outcomes={"h126":bytearray(count),"h194":bytearray(count)}
    stats=Counter()
    witnesses={}
    for k in range(count):
        seed=start+k
        hands=deal(6,Random(seed))
        assert tuple(map(len,hands))==(5,)*6
        traces={}
        for name,policy in (("h126",pre_h191_standard(6)),
                            ("h194",H194PortfolioSix())):
            won,trace=play(hands,policy,Random(seed+10000000),
                           trace=True,cards_per_turn=1)
            outcomes[name][k]=won
            traces[name]=trace
            if k<audit:
                assert (independent_replay(hands,trace)>10)==won
                for _before,moves,_after in trace:
                    assert tuple(seat for seat,_v in moves)==tuple(range(6))
        assert traces["h126"][:3]==traces["h194"][:3]
        if len(traces["h126"])>3:
            public=tuple(traces["h126"][:3])
            old,omass,o=exact_public_team_plan_six(
                public,10000,2,"forward","h116","initial","baseline")
            new,nmass,v=exact_public_team_plan_six(
                public,10000,2,"forward","h116","initial","portfolio")
            assert bool(old)==bool(new)
            if new:
                assert omass==nmass>0 and o[2]<=v[2]
                stats["eligible_public_positions"]+=1
                stats["strict_conditional_improvements"]+=int(o[2]<v[2])
                if k<audit:
                    residual=[list(hand) for hand in hands]
                    for _t,moves,_a in public:
                        for seat,value in moves:
                            residual[seat].remove(value)
                    for seat,pair in enumerate(residual):
                        pair=tuple(sorted(pair))
                        assert prior_play_compatible(pre_h126_six(),pair,public,seat)
                        assert pair in old[seat] and pair in new[seat]
                        assert dict(traces["h194"][3][1])[seat]==new[seat][pair]
        if outcomes["h194"][k] and not outcomes["h126"][k]:
            witnesses.setdefault("rescue",seed)
        if outcomes["h126"][k] and not outcomes["h194"][k]:
            witnesses.setdefault("loss",seed)
        if (k+1)%100==0:
            print("H194_PROGRESS",start,k+1,flush=True)
    rescues,losses,difference,half=paired(outcomes["h194"],outcomes["h126"])
    print("H194_COMPLETE",start,count,"wins",
          {name:sum(x) for name,x in outcomes.items()},
          "stats",dict(stats),"witnesses",witnesses,flush=True)
    print("H194_PAIRED",start,"rescues",rescues,"regressions",losses,
          "delta_pp",round(difference,8),"half95_pp",round(half,8),flush=True)
    return outcomes

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("start",type=int)
    parser.add_argument("count",type=int)
    parser.add_argument("--audit",type=int,default=5)
    args=parser.parse_args()
    cohort(args.start,args.count,args.audit)
