"""Restore ranked public inferences precisely when successor prefetch is disabled.

A non-prefetching target+1 choice is an ordinary rank-ordered choice.
The earlier conservative PrefetchAwareRankedClock skips deductions on
every publicly possible singleton target+1 reveal; after gating, that
exception is unnecessary on rounds whose PUBLIC target count excludes
the prearranged override. This is an exact protocol-specific inverse-choice
improvement, not a guess about opponents' hidden hands.

FOUR STANDARD only. FIVE/SIX computational Bayes champions use distinct
opening-conditioned models, not this FOUR ranked clock.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random

from game import deal, play
from rank_absence_standard import RankedPluralityRescue
from prefetch_aware_standard import PrefetchAwareRankedClock, candidate, paired
from selective_prefetch_standard import SelectivePrefetch, GATES, arms
from final_round_reservation import independent_replay


@dataclass(frozen=True)
class GateAwareRankedClock(PrefetchAwareRankedClock):
    accepted_target_counts: frozenset = frozenset((0,1,2,3))

    def public_absences(self, history):
        absent = [set() for _ in range(self.players)]
        shown = Counter()
        for r,(target,moves,_after) in enumerate(history):
            assigned={v:self.owner(v,target,r,absent)
                      for v in range(target,11)}
            updates=[set() for _ in range(self.players)]
            for seat,played in moves:
                # A successor prefetch can override any earlier owned
                # future value only when its entire public gate was on.
                possible_override=(played==target+1
                                   and shown[played]==2
                                   and shown[target] in self.accepted_target_counts)
                if possible_override:
                    continue
                if played<target:
                    updates[seat].update(
                        v for v,owner in assigned.items()
                        if owner==seat)
                elif played >= target+self.horizon:
                    if assigned[played]==seat:
                        updates[seat].update(
                            v for v,owner in assigned.items()
                            if owner==seat and v<played)
                    else:
                        updates[seat].update(
                            v for v,owner in assigned.items()
                            if owner==seat)
            for seat in range(self.players):
                absent[seat].update(updates[seat])
            shown.update(value for _,value in moves)
        return absent


def policy(gate):
    accepted=GATES[gate]
    clock=GateAwareRankedClock(4,step=-1,horizon=1,
                               reroute="all",accepted_target_counts=accepted)
    base=RankedPluralityRescue(baseline=clock)
    return SelectivePrefetch(base,accepted)


def cohort(start,n,audit=120):
    old=candidate(4)
    conservative=arms(4)
    names=("atleast1","only2","not1","only1")
    policies={"incumbent":old}
    for name in names:
        policies[name+"_conservative"]=conservative[name]
        policies[name+"_aware"]=policy(name)
    outcomes={key:bytearray(n) for key in policies}
    witness={}
    for k in range(n):
        seed=start+k
        hands=deal(4,Random(seed))
        for name,p in policies.items():
            won,trace=play(hands,p,Random(seed+10_000_000),
                           trace=True,cards_per_turn=1)
            outcomes[name][k]=int(won)
            if k<audit:
                assert (independent_replay(hands,trace)>10)==won
                remaining=[list(hand) for hand in hands]
                for rnd,(_target,moves,_after) in enumerate(trace):
                    assert [seat for seat,_ in moves]==[
                        seat for seat,h in enumerate(remaining) if h]
                    for seat,value in moves:
                        remaining[seat].remove(value)
                    clock=p.base.baseline
                    absent=clock.public_absences(trace[:rnd+1])
                    for seat,h in enumerate(remaining):
                        assert not set(h).intersection(absent[seat]),(
                            seed,name,rnd,seat,h,absent[seat])
            if name!="incumbent" and outcomes[name][k]!=outcomes["incumbent"][k]:
                witness.setdefault((name,"rescue" if won else "regression"),seed)
    print("GATE_AWARE_RANK",start,n,"incumbent",sum(outcomes["incumbent"]),flush=True)
    for name in names:
        a,b=name+"_conservative",name+"_aware"
        print("GATE_RANK_ARM",name,
              "conservative",sum(outcomes[a]),
              "aware",sum(outcomes[b]),
              "aware_vs_incumbent",paired(outcomes[b],outcomes["incumbent"]),
              "aware_vs_conservative",paired(outcomes[b],outcomes[a]),
              "rescue",witness.get((b,"rescue")),
              "regression",witness.get((b,"regression")),flush=True)
    return outcomes


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=120)
    a=p.parse_args()
    cohort(a.start,a.count,audit=a.audit)
