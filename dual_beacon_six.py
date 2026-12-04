"""Second, independent 10 codeword: public owner of 2 yields to 10.

Under the actual RebalancedSix first-round ownership row, only seat 3 is
assigned 10. No other seat can naturally choose 10: the only alternative
to an owned choice is the minimum of a five-card hand, and there are only
three 10s. Thus an attributed (4,10) is an unambiguous signal if preagreed
to mean seat 4 still holds exactly one 2.

On the next round, ONLY IF the public target is 2, seat 4 plays that
retained 2 and every other player avoids 2. On other histories this uses
the previous BeaconYieldSix policy, including the seat-0 1 beacon.
It is legal STANDARD one-card play with only public information.
This is an experiment, not a verified improvement.
"""
from dataclasses import dataclass
from math import sqrt
from random import Random

from beacon_yield_six import BeaconYieldSix
from final_round_reservation import independent_replay
from game import deal, play
from rebalanced_six import RebalancedSix

BEACON = BeaconYieldSix()
ORIGINAL = RebalancedSix()


@dataclass(frozen=True)
class DualBeaconSix:
    def __call__(self, hand, target, history, player, rng):
        old=BEACON(hand,target,history,player,rng)
        if not history:
            if player==4 and old==2 and hand.count(2)==1 and 10 in hand:
                return 10
            return old
        if (len(history)!=1 or target!=2
                or dict(history[0][1]).get(4)!=10):
            return old
        if player==4:
            if hand.count(2)!=1:
                raise AssertionError("second beacon was not an exact private certificate")
            return 2
        if old!=2:
            return old
        other=tuple(v for v in hand if v!=2)
        if not other:
            raise AssertionError("four-card hand cannot all contain 2")
        replacement=BEACON(other,target,history,player,rng)
        if replacement==2 or replacement not in hand:
            raise AssertionError("invalid alternate play")
        return replacement


def paired(new,old):
    n=len(new)
    if n<2 or len(old)!=n:
        raise ValueError("paired vectors required")
    rescue=sum(bool(a) and not bool(b) for a,b in zip(new,old))
    regression=sum(bool(b) and not bool(a) for a,b in zip(new,old))
    d=(rescue-regression)/n
    variance=((rescue+regression)/n-d*d)*n/(n-1)
    return rescue,regression,round(100*d,5),round(196*sqrt(variance/n),5)


def cohort(start,count,audit=40):
    old=bytearray(count)
    new=bytearray(count)
    policy=DualBeaconSix()
    dual_seen=0
    dual_stalled=0
    for i in range(count):
        seed=start+i
        hands=deal(6,Random(seed))
        for n,s in enumerate((BEACON,policy)):
            if i<audit:
                won,hist=play(hands,s,cards_per_turn=1,trace=True)
                assert (independent_replay(hands,hist)>10)==won
                assert all(len(moves)==6 for _,moves,_ in hist)
                if n==1 and hist[0][1][4]==(4,10):
                    dual_seen+=1
                    if hist[0][2]==2:
                        dual_stalled+=1
                        assert len(hist)>=2
                        assert dict(hist[1][1])[4]==2
                        assert sum(v==2 for _,v in hist[1][1])==1
                        assert hist[1][2]>=3
            else:
                won=play(hands,s,cards_per_turn=1)
            (old if n==0 else new)[i]=won
    r,l,d,h=paired(new,old)
    first_rescue=next((start+i for i,(a,b) in enumerate(zip(new,old)) if a and not b),None)
    first_regression=next((start+i for i,(a,b) in enumerate(zip(new,old)) if b and not a),None)
    print("SIX_DUAL_BEACON",start,count,"beacon_wins",sum(old),
          "dual_wins",sum(new),"rescues",r,"regressions",l,
          "gain_pp",d,"95half_pp",h,
          "first_rescue",first_rescue,"first_regression",first_regression,
          "audit_dual",dual_seen,"audit_target2_branch",dual_stalled,
          flush=True)
    return old,new


if __name__=="__main__":
    import sys
    start=int(sys.argv[1]) if len(sys.argv)>1 else 197600000
    n=int(sys.argv[2]) if len(sys.argv)>2 else 4000
    cohort(start,n,min(70,n))
