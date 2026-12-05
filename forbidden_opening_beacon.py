"""Certified opening 10 beacon under exact FIVE/SIX advanced opening support.

Exhaustive physical-card census independently establishes that seat 0's
ACTUAL protected advanced reference opening can NEVER naturally play 10.
Its attributed opening 10 therefore certifies the deliberate branch:
reference would have played 1, exactly one copy of 1 was in own hand,
and a 10 was available. On round two, when target stays 1, seat0 plays
the retained 1 and everyone else avoids 1. No erasure sentinels.
The exact late Bayesian specialist must condition on this new full policy.
"""
from dataclasses import dataclass
from collections import Counter
from random import Random
import argparse

from game import deal, play
from final_round_reservation import independent_replay
from policy_conditioned_posterior import (
    actual_shield, ConditionedFifth, PolicyConditionedPosterior)
from conditioned_spare_six import ConditionedSpareSix,spare_seats
from fifth_five import fifth_seat
from last_copy_shield_standard import paired


def sender_seat(players):
    # FIVE's PublicInference decoder would falsely conclude owner seat 0
    # lacks target 1 if seat 0 deliberately revealed a beacon 10.
    # Seat 1 is NOT opening owner of 1; its opening 10 is also forbidden.
    return 1 if players == 5 else 0


@dataclass(frozen=True)
class ForbiddenOpeningBeacon:
    reference: object
    players: int
    relay: bool = True

    def __post_init__(self):
        if self.players not in (5, 6):
            raise ValueError("opening certificate proved for FIVE/SIX only")

    def __call__(self, hand, target, history, player, rng):
        old = self.reference(hand,target,history,player,rng)
        if not history and player == sender_seat(self.players):
            # This precisely matches the branch proved by exhaustive support.
            if old == 1 and hand.count(1) == 1 and 10 in hand:
                return 10
            return old
        if (self.relay and len(history) == 1 and target == 1
                and dict(history[0][1]).get(sender_seat(self.players)) == 10):
            if player == sender_seat(self.players):
                if hand.count(1) != 1:
                    raise AssertionError("public 10 certificate of retained one violated")
                return 1
            if old == 1:
                alternatives = [v for v in hand if v != 1]
                if not alternatives:
                    raise AssertionError("recipient has no non-target move")
                return min(alternatives)
        return old


def team(players):
    base=actual_shield(players)
    advanced = lambda policy: (
        ConditionedFifth(policy) if players == 5
        else ConditionedSpareSix(policy,"high"))
    return {
        "incumbent": advanced(base),
        "beacon_raw": advanced(ForbiddenOpeningBeacon(base,players,False)),
        "beacon_relay": advanced(ForbiddenOpeningBeacon(base,players,True)),
    }


def cohort(players,start,count,audit=20):
    if players not in (5,6) or count < 2:
        raise ValueError("five/six nontrivial paired games only")
    arms=team(players)
    outcomes={name:bytearray(count) for name in arms}
    seen=Counter()
    first={}
    cutoff=30//players-2
    for i in range(count):
        seed=start+i
        physical=deal(players,Random(seed))
        results={}
        for name,policy in arms.items():
            won,trace=play(physical,policy,Random(seed+10_000_000),
                           True,1)
            outcomes[name][i]=won
            results[name]=trace
            if i<audit:
                assert (independent_replay(physical,trace)>10)==won
                assert all(tuple(p for p,_ in moves)==tuple(range(players))
                           for _,moves,_ in trace)
        baseline=results["incumbent"]
        for name in ("beacon_raw","beacon_relay"):
            trace=results[name]
            if dict(trace[0][1])[sender_seat(players)]==10:
                seen[(name,"signals")]+=1
                assert physical[sender_seat(players)].count(1)==1, ("false opening beacon",seed)
                if name=="beacon_relay" and len(trace)>1 and trace[1][0]==1:
                    assert dict(trace[1][1])[sender_seat(players)]==1
                    assert sum(card==1 for _,card in trace[1][1])==1
                    assert trace[1][2]>1
                    seen[(name,"certified_relay")]+=1
            changed=trace[:cutoff]!=baseline[:cutoff]
            seen[(name,"changed_opening")]+=changed
            if changed or i<audit:
                if len(trace)>cutoff:
                    residual=[list(h) for h in physical]
                    for _,moves,_ in trace[:cutoff]:
                        for p,v in moves:
                            residual[p].remove(v)
                    chosen=(fifth_seat(trace[cutoff-1][2]) if players==5
                            else spare_seats(trace[:cutoff])[1])
                    reference=arms[name].reference
                    posterior=PolicyConditionedPosterior(
                        players,reference,residual[chosen],trace[:cutoff],chosen)
                    assert posterior.supports(tuple(tuple(h) for h in residual)), (
                        "altered-opening posterior excludes real physical world",
                        players,seed,name)
                    seen[(name,"actual_world_supported")]+=1
            if won and not outcomes["incumbent"][i]:
                first.setdefault((name,"rescue"),seed)
            if not won and outcomes["incumbent"][i]:
                first.setdefault((name,"regression"),seed)
    for name in ("beacon_raw","beacon_relay"):
        r,l,d,h=paired(outcomes[name],outcomes["incumbent"])
        print("FORBIDDEN_BEACON_FULL",players,start,count,name,
              "wins",sum(outcomes[name]),
              "incumbent",sum(outcomes["incumbent"]),
              "rescues",r,"regressions",l,
              "delta_pp",round(d,5),"half95_pp",round(h,5),
              "sender",sender_seat(players),"signals",seen[(name,"signals")],
              "guaranteed_relay",seen[(name,"certified_relay")],
              "changed_openings",seen[(name,"changed_opening")],
              "worlds_supported",seen[(name,"actual_world_supported")],
              "witnesses",{key[1]:v for key,v in first.items() if key[0]==name},
              flush=True)
    return outcomes


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(5,6))
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=20)
    args=p.parse_args()
    cohort(args.players,args.start,args.count,args.audit)
