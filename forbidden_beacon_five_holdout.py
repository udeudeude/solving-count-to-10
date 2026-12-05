"""Predeclared TWO independent five-player STANDARD held-out cohorts.

Only preselected challenger ForbiddenOpeningBeacon(actual_shield(5), relay=True)
versus its own correct reference ConditionedFifth(actual_shield(5)).
The new codeword was selected on exact physical-action support, then
development on 491500000..491500349; the two seed ranges here have
not been used for choosing the codebook or policy.

Runs genuine original-engine one-card full games with same physical seed
per arm. Public attributable plays, legal noncommunication and actual
policy-conditioned terminal beliefs are independently audited.
"""
from collections import Counter
from random import Random
import argparse

from forbidden_opening_beacon import team, sender_seat
from game import deal,play
from final_round_reservation import independent_replay
from fifth_five import fifth_seat
from policy_conditioned_posterior import PolicyConditionedPosterior
from last_copy_shield_standard import paired


def holdout(start,count,audit=30):
    if count<2:
        raise ValueError("at least two independent paired deals")
    players=5
    arms=team(players)
    old=arms["incumbent"]
    new=arms["beacon_relay"]
    previous=bytearray(count)
    challenger=bytearray(count)
    stats=Counter()
    witnesses={}
    cutoff=4
    for i in range(count):
        seed=start+i
        physical=deal(players,Random(seed))
        a,ha=play(physical,old,Random(seed+10_000_000),True,1)
        b,hb=play(physical,new,Random(seed+10_000_000),True,1)
        previous[i]=a
        challenger[i]=b
        if i<audit:
            assert (independent_replay(physical,ha)>10)==a
            assert (independent_replay(physical,hb)>10)==b
            assert all(tuple(p for p,_ in moves)==tuple(range(5))
                       for _,moves,_ in hb)
        if dict(hb[0][1]).get(sender_seat(5))==10:
            assert physical[sender_seat(5)].count(1)==1
            stats["genuine_beacons"]+=1
            if len(hb)>1 and hb[1][0]==1:
                assert dict(hb[1][1])[sender_seat(5)]==1
                assert sum(v==1 for _,v in hb[1][1])==1
                assert hb[1][2]>1
                stats["guaranteed_relays"]+=1
        changed=ha[:cutoff]!=hb[:cutoff]
        stats["changed_openings"]+=changed
        if (i<audit or changed) and len(hb)>cutoff:
            residual=[list(hand) for hand in physical]
            for _,moves,_ in hb[:cutoff]:
                for p,v in moves:residual[p].remove(v)
            chosen=fifth_seat(hb[cutoff-1][2])
            posterior=PolicyConditionedPosterior(
                5,new.reference,residual[chosen],hb[:cutoff],chosen)
            assert posterior.supports(tuple(tuple(h) for h in residual)),(
                "true physical world excluded by changed opening",
                seed,chosen)
            stats["true_world_supported"]+=1
        if b and not a:witnesses.setdefault("rescue",seed)
        if a and not b:witnesses.setdefault("regression",seed)
    r,l,d,h=paired(challenger,previous)
    print("FIVE_NO_SENTINEL_INDEPENDENT_HOLDOUT",start,count,
          "reference_wins",sum(previous),
          "challenger_wins",sum(challenger),
          "rescues",r,"regressions",l,
          "gain_pp",round(d,6),"half95_pp",round(h,6),
          "counts",dict(stats),
          "witnesses",witnesses,flush=True)
    return previous,challenger


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=30)
    a=p.parse_args()
    holdout(a.start,a.count,a.audit)
