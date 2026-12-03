"""Legal dynamic public-role Bayesian planners for six-player STANDARD play.

The pre-dealt BookSix opening is unchanged. At round four, all players infer
the SAME top two or three specialist seat identities from only the first
three attributable PUBLIC plays. Each nominated seat independently computes
the same complete-public posterior contingent plan and executes ONLY its
own hypothetical-hand entry. Neither actual opponent cards nor after-deal
messages are inputs. Every active seat plays exactly one card.

Exact posterior best responses make three coordinated seats conditionally
noninferior to TWO dynamic seats for any given public history under the
specified model. No theorem compares different nominations to the original
fixed-seat ThirdSix or guarantees global success.
"""
from dataclasses import dataclass
from random import Random
from math import sqrt

from evolved_codebook import BookSix
from game import deal, play
from final_round_reservation import independent_replay
from joint_six import public_team_plan
from joint_three_six import public_three_plan
from public_role_oracle import public_nominations
from third_six import ThirdSix


@dataclass(frozen=True)
class DynamicRoleSix:
    mode: str = "productive"
    seats: int = 3

    def __post_init__(self):
        if self.mode not in ("fixed","reverse","productive","collided"):
            raise ValueError("only frozen public nomination protocols")
        if self.seats not in (2,3):
            raise ValueError("two or three common-public specialists")

    def __call__(self, hand, target, history, player, rng):
        base=BookSix()
        old=base(hand,target,history,player,rng)
        if len(history)!=3 or len(hand)!=2 or hand[0]==hand[1]:
            return old
        nominees=public_nominations(6,history,self.mode)[:self.seats]
        if player not in nominees:
            return old
        if self.seats==2:
            seats, plan, diag=public_team_plan(history,self.mode)
        else:
            seats, plan, diag=public_three_plan(history,self.mode)
        assert seats==nominees
        return plan.get(player,{}).get(tuple(sorted(hand)),old)


def paired(new, old):
    n=len(new)
    rescued=sum(a and not b for a,b in zip(new,old))
    regressed=sum(b and not a for a,b in zip(new,old))
    d=(rescued-regressed)/n
    variance=((rescued+regressed)/n-d*d)*n/(n-1)
    return rescued,regressed,100*d,196*sqrt(max(variance,0)/n)


def cohort(start,n,audit=16):
    policies={
        "incumbent_third":ThirdSix(),
        "public_reverse_three":DynamicRoleSix("reverse",3),
        "public_productive_three":DynamicRoleSix("productive",3),
        "public_collided_three":DynamicRoleSix("collided",3),
        "public_productive_two":DynamicRoleSix("productive",2),
    }
    data={k:bytearray(n) for k in policies}
    for i in range(n):
        seed=start+i
        hands=deal(6,Random(seed))
        for name,policy in policies.items():
            if i<audit:
                won,history=play(hands,policy,Random(seed+10_000_000),
                                 trace=True,cards_per_turn=1)
                assert (independent_replay(hands,history)>10)==won
            else:
                won=play(hands,policy,Random(seed+10_000_000),
                         cards_per_turn=1)
            data[name][i]=won
    old=data["incumbent_third"]
    for name,result in data.items():
        r,l,d,h=paired(result,old)
        print("LEGAL_PUBLIC_ROLES",start,n,name,
              "wins",sum(result),"incumbent",sum(old),
              "rescued",r,"regressed",l,
              "difference_pp",round(d,4),
              "95half_pp",round(h,4),
              "rescue_witness",next((start+i for i,(a,b) in
                                   enumerate(zip(result,old))
                                   if a and not b),None),
              "failure_witness",next((start+i for i,(a,b) in
                                    enumerate(zip(result,old))
                                    if b and not a),None),flush=True)
    return data


if __name__=="__main__":
    import sys
    start=int(sys.argv[1]) if len(sys.argv)>1 else 94000000
    n=int(sys.argv[2]) if len(sys.argv)>2 else 120
    cohort(start,n)
