"""External skeptical audit: when inherited owner-absence claims become false.

This is an OUTSIDE observer of physical hands. It is never called from
a player's policy. Its purpose is to distinguish a new false inference
caused by signaling from one already present under the inherited late
Bayesian response. All game actions still use private hands only.
"""
from collections import Counter
from random import Random
import argparse

from game import deal, play
from public_inference import PublicInference
from policy_conditioned_posterior import actual_shield, ConditionedFifth
from nine_forbidden_beacon import NineBeacon


def first_false(hands, transcript, policy):
    remaining=[list(h) for h in hands]
    for round_index in range(len(transcript)+1):
        absent, counts=policy.observed_absences(transcript[:round_index])
        for seat in range(len(hands)):
            if len(hands[seat])-round_index != len(remaining[seat]):
                raise AssertionError(("hand-size conservation broken",seat,round_index))
            intersection=absent[seat] & set(remaining[seat])
            if intersection:
                return round_index,seat,tuple(sorted(intersection))
        if round_index<len(transcript):
            for seat,card in transcript[round_index][1]:
                remaining[seat].remove(card)
    return None


def run(start,count):
    base=actual_shield(5)
    pi=PublicInference(5,"cycle","owner_certificate",3)
    arms={
        "shield":base,
        "incumbent":ConditionedFifth(base),
        "nine_raw":ConditionedFifth(NineBeacon(base,5,False)),
        "nine_relay":ConditionedFifth(NineBeacon(base,5,True)),
    }
    tally=Counter()
    witnesses={}
    for seed in range(start,start+count):
        physical=deal(5,Random(seed))
        for name,policy in arms.items():
            _,transcript=play(physical,policy,Random(seed+10_000_000),True,1)
            false=first_false(physical,transcript,pi)
            if false is None:
                continue
            round_index,seat,values=false
            tally[(name,round_index)]+=1
            witnesses.setdefault((name,round_index),(seed,seat,values))
            if round_index<4:
                raise AssertionError(("unexpected false opening inference",
                                      name,seed,false))
    print("INHERITED_OWNER_ABSENCE_AUDIT",start,count,
          "first_false_by_round",{str(k):v for k,v in tally.items()},
          "witnesses",{str(k):v for k,v in witnesses.items()},flush=True)
    return tally


if __name__=="__main__":
    a=argparse.ArgumentParser()
    a.add_argument("start",type=int)
    a.add_argument("count",type=int)
    p=a.parse_args()
    run(p.start,p.count)
