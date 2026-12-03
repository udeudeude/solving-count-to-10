"""Exact fourth-seat Bayesian best response for five-player STANDARD play.

The first four rounds follow the established five_champion() convention.
At the fifth round, two seats execute their shared JointFive contingent
public plan, a third follows its own exactly conditioned ThirdFive
best response, and the FOURTH designated seat calculates an exact best
response to all those ACTUAL contingent protocols. The fifth seat stays on
the original Book. No one sees real opponents' hidden cards or communicates
after dealing. Each active seat reveals one card, including at the end.

This sequential additional best response has a conditional-expectation
noninferiority theorem versus ThirdFive, but not pointwise deal dominance
or globally optimal joint planning.

Development smoke: 87900000 (150 paired deals); reserved independent
confirmation before evaluating either: 88000000 and 88100000
(10,000 paired deals each). Never tune against these held-out cohorts.
"""
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import comb
from random import Random

from exact_belief import candidate_pairs, prior_play_compatible
from exact_expectation import win_from_fourth
from five_exact import five_champion
from game import deal, play
from joint_five import public_team_plan
from third_five import ThirdFive, third_seat
from search_multiplayer_protocols import paired


def fourth_seat(target):
    return (third_seat(target) + 1) % 5


@lru_cache(maxsize=512)
def public_third_table(history):
    """Reconstruct third teammate's complete preagreed action table PUBLICLY.

    This is not a revelation of that player's actual private pair. The table
    maps all possible third-seat pairs to the action ThirdFive would take for
    that pair. Impossible pairs need not have an entry.
    """
    if len(history) != 4:
        raise ValueError("requires four public rounds")
    target=history[-1][2]
    p=third_seat(target)
    base=five_champion()
    played=Counter(v for _,moves,_ in history for _,v in moves)
    residual=Counter({v:3-played[v] for v in range(1,11)})
    if any(residual[v]==0 for v in range(target,11)):
        return {}
    pool=[v for v in range(1,11) for _ in range(residual[v])]
    third=ThirdFive(base)
    mapping={}
    for pair in candidate_pairs(pool):
        if not prior_play_compatible(base,pair,history,p):
            continue
        try:
            action=third(pair,target,history,p,Random(0))
        except AssertionError as exc:
            # A locally compatible pair need not extend to a full physical
            # deal. Never use the exceptional pair in a real posterior.
            if (not any(mark in str(exc) for mark in
                    ("posterior normalization", "no compatible posterior hands"))):
                raise
            continue
        if action not in pair:
            raise AssertionError("imagined third teammate played absent card")
        mapping[pair]=action
    return mapping


def fourth_scores(hand,target,history,player,coordinated=True):
    """Exact wins for each of own cards and weighted posterior mass.

    coordinated=False computes a pure base-policy reference to cross-check
    independently against the existing five_scores implementation.
    """
    if (len(history)!=4 or len(hand)!=2 or hand[0]==hand[1]
            or player!=fourth_seat(target)):
        raise ValueError("requires flexible publicly designated fifth-round seat")
    base=five_champion()
    played=Counter(v for _,moves,_ in history for _,v in moves)
    residual=tuple(3-played[v] for v in range(1,11))
    own=Counter(hand)
    pool=tuple(residual[v-1]-own[v] for v in range(1,11))
    if min(pool)<0 or sum(pool)!=8:
        raise ValueError("inconsistent personal and public cards")
    if coordinated and any(residual[v-1]==0 for v in range(target,11)):
        return 0,0,1

    maps={}
    third_map={}
    if coordinated:
        pair_seats,maps,_=public_team_plan(history)
        assert len(maps)==2
        assert player not in pair_seats
        third_map=public_third_table(history)
        assert player!=third_seat(target)

    possible=candidate_pairs([v for v in range(1,11)
                              for _ in range(pool[v-1])])
    others=tuple(p for p in range(5) if p!=player)
    options=[]
    for p in others:
        opts=[]
        for pair in possible:
            if not prior_play_compatible(base,pair,history,p):
                continue
            if p in maps:
                # A truly possible partner pair must occur in the public map.
                action=maps[p].get(pair)
                if action is None:
                    continue
            elif coordinated and p==third_seat(target):
                action=third_map.get(pair)
                if action is None:
                    continue
            else:
                action=base(pair,target,history,p,Random(0))
            if action not in pair:
                raise AssertionError("imaginary fifth-round play is illegal")
            opts.append((pair[0]-1,pair[1]-1,action-1))
        if not opts:
            raise AssertionError(("no hypothetical hands for",p))
        options.append(tuple(opts))

    @lru_cache(maxsize=None)
    def visit(i,left,reveals):
        if i==len(others):
            if any(left):
                return 0,0,0
            scores=[]
            for card in hand:
                fourth=list(reveals)
                fourth[card-1]+=1
                scores.append(int(win_from_fourth(
                    target,tuple(fourth),residual)))
            return scores[0],scores[1],1
        score0=score1=total=0
        for a,b,action in options[i]:
            if left[a]<(2 if a==b else 1) or left[b]<1:
                continue
            ways=comb(left[a],2) if a==b else left[a]*left[b]
            nxt=list(left);nxt[a]-=1;nxt[b]-=1
            future=list(reveals);future[action]+=1
            x,y,n=visit(i+1,tuple(nxt),tuple(future))
            score0+=ways*x;score1+=ways*y;total+=ways*n
        return score0,score1,total

    result=visit(0,pool,(0,)*10)
    if not 0<result[2]<=2520:
        raise AssertionError(("fourth-seat posterior normalizer",result))
    return result


@dataclass(frozen=True)
class FourthFive:
    base: object = None

    def __post_init__(self):
        from public_inference import PublicInference
        incumbent=five_champion()
        if self.base is None:
            object.__setattr__(self,"base",incumbent)
        elif self.base!=incumbent:
            raise ValueError("posterior requires exact established five-player opening")

    def __call__(self,hand,target,history,player,rng):
        old=ThirdFive(self.base)(hand,target,history,player,rng)
        if (len(history)!=4 or len(hand)!=2 or hand[0]==hand[1]
                or player!=fourth_seat(target)):
            return old
        played=Counter(v for _,moves,_ in history for _,v in moves)
        if any(played[v]==3 for v in range(target,11)):
            return old
        s0,s1,_=fourth_scores(hand,target,history,player)
        if hand[0]==old and s1>s0:
            return hand[1]
        if hand[1]==old and s0>s1:
            return hand[0]
        return old


def cohort(start,n,audit=0):
    from final_round_reservation import independent_replay
    base=five_champion()
    policies={"third":ThirdFive(base),"fourth":FourthFive(base)}
    out={name:bytearray(n) for name in policies}
    for i in range(n):
        seed=start+i
        hands=deal(5,Random(seed))
        for name,policy in policies.items():
            if i<audit:
                won,history=play(hands,policy,Random(seed+10000000),
                                 cards_per_turn=1,trace=True)
                assert (independent_replay(hands,history)>10)==won
            else:
                won=play(hands,policy,Random(seed+10000000),
                         cards_per_turn=1)
            out[name][i]=won
    return out


def report(start,out):
    old,new=out["third"],out["fourth"]
    resc,lost,gain,half=paired(new,old)
    first_regression=next((start+i for i,(a,b) in enumerate(zip(new,old))
                           if b and not a),None)
    first_rescue=next((start+i for i,(a,b) in enumerate(zip(new,old))
                       if a and not b),None)
    print("FIVE_FOURTH",start,"n",len(old),"third",sum(old),
          "fourth",sum(new),"rescue",resc,"regress",lost,
          "paired_gain_pp",round(gain*100,5),
          "paired_95_half_pp",round(half*100,5),
          "regression_seed",first_regression,
          "rescue_seed",first_rescue,flush=True)


if __name__=="__main__":
    import sys
    start=int(sys.argv[1]) if len(sys.argv)>1 else 87900000
    n=int(sys.argv[2]) if len(sys.argv)>2 else 100
    report(start,cohort(start,n,audit=min(30,n)))
