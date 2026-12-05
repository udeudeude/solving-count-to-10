"""A genuinely playable beacon-aware FIVE/SIX Bayesian continuation.

The beacon is part of the ACTUAL reference policy used to reconstruct every
hypothetical opening, so the terminal specialist does not silently reuse the
unmodified policy's likelihood. Other teammates may still internally follow
the older deterministic fallback, but the outer posterior models their
actual behavior, including that fallback.

This is developmental and contains no external terminal oracle in a player.
"""
from collections import Counter
from random import Random
import argparse

from game import deal,play
from final_round_reservation import independent_replay
from erasure_beacon_standard import ErasureBeacon,decode
from policy_conditioned_posterior import (
    actual_shield,ConditionedFifth,PolicyConditionedPosterior)
from conditioned_spare_six import ConditionedSpareSix,spare_seats
from fifth_five import fifth_seat
from last_copy_shield_standard import paired


def arms(players,seat=0,round_index=1,marker=7):
    if players not in (5,6):
        raise ValueError("FIVE/SIX only")
    shield=actual_shield(players)
    beacon=ErasureBeacon(shield,players,seat,round_index,marker)
    if players==5:
        return {
            "incumbent": ConditionedFifth(shield),
            "beacon_reference": beacon,
            "beacon_conditioned": ConditionedFifth(beacon),
        }
    return {
        "incumbent": ConditionedSpareSix(shield,"high"),
        "beacon_reference": beacon,
        "beacon_conditioned": ConditionedSpareSix(beacon,"high"),
    }


def residual_from_prefix(initial,prefix):
    state=[list(hand) for hand in initial]
    for _,moves,_ in prefix:
        for seat,value in moves:
            assert value in state[seat]
            state[seat].remove(value)
    return tuple(tuple(h) for h in state)


def cohort(players,start,count,seat=0,round_index=1,marker=7,audit=12):
    team=arms(players,seat,round_index,marker)
    cutoff=(30//players)-2
    outcomes={name:bytearray(count) for name in team}
    stats=Counter()
    first={}
    for i in range(count):
        seed=start+i
        hands=deal(players,Random(seed))
        traces={}
        for name,policy in team.items():
            won,history=play(hands,policy,Random(seed+10_000_000),
                             cards_per_turn=1,trace=True)
            outcomes[name][i]=won
            traces[name]=history
            if i<audit:
                assert (independent_replay(hands,history)>10)==won
                assert all(tuple(p for p,_ in moves)==tuple(range(players))
                           for _,moves,_ in history)
        sh=traces["beacon_reference"]
        new=traces["beacon_conditioned"]
        assert sh[:cutoff]==new[:cutoff],(
            "terminal specialist changed beacon opening",players,seed)
        changed=traces["incumbent"][:cutoff]!=sh[:cutoff]
        stats["changed_opening"]+=int(changed)
        if changed: first.setdefault("changed_opening",seed)
        message=decode(sh,players,seat,round_index)
        if message is not None:
            stats["decoded_signal"]+=1
            stats["decoded_one"]+=int(message==1)
            first.setdefault("signal",seed)
        if len(sh)>cutoff and (i<audit or changed):
            residual=residual_from_prefix(hands,sh[:cutoff])
            target=sh[cutoff-1][2]
            chosen=(fifth_seat(target) if players==5
                    else spare_seats(sh[:cutoff])[1])
            own=residual[chosen]
            posterior=PolicyConditionedPosterior(
                players,team["beacon_reference"],own,sh[:cutoff],chosen)
            assert posterior.supports(residual),(
                "correct beacon-conditioned model excluded true world",
                players,seed,chosen)
            stats["audited_actual_world_support"]+=1
        if outcomes["beacon_conditioned"][i] and not outcomes["incumbent"][i]:
            first.setdefault("rescue",seed)
        if outcomes["incumbent"][i] and not outcomes["beacon_conditioned"][i]:
            first.setdefault("regression",seed)
    print("BEACON_CONDITIONED",players,start,count,
          "sender",seat,"round",round_index,"marker",marker,
          "wins",{k:sum(v) for k,v in outcomes.items()},
          "counts",dict(stats),"first",first,flush=True)
    for name in ("beacon_reference","beacon_conditioned"):
        r,l,d,h=paired(outcomes[name],outcomes["incumbent"])
        print("BEACON_CONDITIONED_PAIRED",players,start,name,
              "rescues",r,"regressions",l,
              "delta_pp",round(d,6),"half95_pp",round(h,6),flush=True)
    return outcomes,stats


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(5,6))
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--seat",type=int,default=0)
    p.add_argument("--round",type=int,default=1,dest="round_index")
    p.add_argument("--marker",type=int,default=7)
    p.add_argument("--audit",type=int,default=12)
    a=p.parse_args()
    cohort(a.players,a.start,a.count,a.seat,a.round_index,a.marker,a.audit)
