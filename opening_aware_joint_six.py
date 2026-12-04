"""Correct-opening posterior for two joint six-player STANDARD specialists.

For the first three rounds every seat follows the supplied deterministic
opening. Public attributable actions identify only HYPOTHETICAL possible
opponent hands. Two nominated seats construct the same physical-copy-weighted
posterior plan and select their own fourth-round cards privately. Fifth-round
cards are forced; no after-deal discussion or private-hand revelation.
"""
from dataclasses import dataclass
from math import sqrt
from random import Random
import sys
from evolved_codebook import BookSix
from rebalanced_six import RebalancedSix
from exact_expectation import ExactExpectationDecision
from final_round_reservation import independent_replay
from game import deal, play
from joint_six import JointSix, nominated_seats, public_team_plan

@dataclass(frozen=True)
class OpeningAwareJointSix:
    base: object

    def __call__(self, hand, target, history, player, rng):
        old = self.base(hand, target, history, player, rng)
        if (len(history) != 3 or len(hand) != 2 or
            hand[0] == hand[1] or player not in nominated_seats(target)):
            return old
        _, maps, _ = public_team_plan(history, "fixed", self.base)
        return maps.get(player, {}).get(tuple(sorted(hand)), old)

def paired(a, b):
    n = len(a)
    if n <= 1 or len(b) != n:
        raise ValueError("invalid paired observations")
    rescue = sum(x and not y for x, y in zip(a,b))
    regressed = sum(y and not x for x,y in zip(a,b))
    d = (rescue-regressed)/n
    var = ((rescue+regressed)/n-d*d)*n/(n-1)
    return rescue,regressed,round(100*d,6),round(196*sqrt(max(0,var)/n),6)

def cohort(start, n, audit=8):
    old, new = BookSix(), RebalancedSix()
    policies = {
        "book_simple":old,
        "book_single":ExactExpectationDecision(old,"target"),
        "book_joint":JointSix(),
        "rebalanced_simple":new,
        "rebalanced_single":ExactExpectationDecision(new,"target"),
        "rebalanced_joint":OpeningAwareJointSix(new),
    }
    outcomes = {k:bytearray(n) for k in policies}
    gains = []
    positive = 0
    witnesses = {}
    for i in range(n):
        seed = start+i
        hands = deal(6,Random(seed))
        openings = {}
        for name,policy in policies.items():
            if i<audit or name=="rebalanced_simple":
                result,trace=play(hands,policy,Random(seed+10000000),
                                  cards_per_turn=1,trace=True)
                if i<audit:
                    assert (independent_replay(hands,trace)>10)==result
                    assert all(len(moves)==6 for _,moves,_ in trace)
                    openings[name]=trace[:3]
                if name=="rebalanced_simple": public=trace[:3]
            else:
                result=play(hands,policy,Random(seed+10000000),
                            cards_per_turn=1)
            outcomes[name][i]=result
        if i<audit:
            assert openings["book_simple"]==openings["book_single"]==openings["book_joint"]
            assert openings["rebalanced_simple"]==openings["rebalanced_single"]==openings["rebalanced_joint"]
        if len(public)==3 and public[2][2]<=10:
            _,_,diag=public_team_plan(tuple(public),"fixed",new)
            first,single,joint,mass,_=diag
            if mass:
                assert 0<=first<=single<=joint<=mass
                gains.append((joint-single)/mass)
                positive+=int(joint>single)
            else:gains.append(0.)
        else:gains.append(0.)
        for challenger,incumbent in (("rebalanced_joint","book_joint"),
                                    ("rebalanced_joint","rebalanced_single")):
            x,y=outcomes[challenger][i],outcomes[incumbent][i]
            if x!=y:witnesses.setdefault((challenger,incumbent,bool(x)),seed)
    for name,result in outcomes.items():
        print("OPENING_AWARE_WINS",start,n,name,sum(result),flush=True)
    for challenger,incumbent in (
        ("book_joint","book_single"),
        ("rebalanced_single","rebalanced_simple"),
        ("rebalanced_joint","rebalanced_single"),
        ("rebalanced_joint","book_joint"),
        ("rebalanced_joint","rebalanced_simple")):
        print("OPENING_AWARE_PAIRED",start,n,challenger,incumbent,
              paired(outcomes[challenger],outcomes[incumbent]),
              "rescue_seed",witnesses.get((challenger,incumbent,True)),
              "regression_seed",witnesses.get((challenger,incumbent,False)),
              flush=True)
    mean=sum(gains)/n
    variance=sum((v-mean)**2 for v in gains)/(n-1)
    print("OPENING_AWARE_EXACT",start,n,
          "joint_vs_single_expected_gain_pp",round(100*mean,6),
          "95_half_pp",round(196*sqrt(variance/n),6),
          "positive_histories",positive,flush=True)
    return outcomes

if __name__=="__main__":
    cohort(int(sys.argv[1]) if len(sys.argv)>1 else 101100000,
           int(sys.argv[2]) if len(sys.argv)>2 else 60)
