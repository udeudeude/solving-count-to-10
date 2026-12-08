"""H273: prospectively frozen public-pair collision census for FOUR/FIVE/SIX.

All nomination decisions use ONLY public attributed actions. True residual
hands are inspected only AFTER champion source games, by the experiment
auditor, to LABEL whether a hypothetical certified double-target rank
arbitration would collide, uniquely progress, or be silent. No challenger
wins are claimed, and no live decision is given other players' cards.
"""
import argparse
import json
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h266_public_nominator_census import CUT, SIZES, eligible, public_nominees
from h272_two_seat_risk_geometry import geometry

SEEDS = {
    4: (1951400000, 1952400000),
    5: (1951500000, 1952500000),
    6: (1951600000, 1952600000),
}
GAMES = {4:300, 5:400, 6:500}
MODES = ("adjacent_shift", "h272_original", "two_low_exposure",
         "exposure_extremes", "antipodal", "after_spender_low",
         "predecessor_low")


def public_pairs(players, target, prefix):
    """Seven deterministic PRESELECTED publicly executable nominations."""
    if players not in CUT or len(prefix) != CUT[players]:
        raise ValueError("unsupported count or incorrect round")
    nominees = public_nominees(players, target, prefix)
    rot = nominees["rotate"]
    exposed = Counter(seat for _,moves,_ in prefix
                      for seat,rank in moves if rank > target)
    low = sorted(range(players), key=lambda s:
                 (exposed[s], (s-rot) % players))
    high = sorted(range(players), key=lambda s:
                  (-exposed[s], (s-rot) % players))
    shifted = (target + len(prefix)) % players
    spend_next = nominees["after_spender"]

    def pair(a,b):
        a %= players
        b %= players
        if a == b:
            b = (a+1) % players
        return (a,b)

    return {
        "adjacent_shift": pair(shifted, shifted+1),
        "h272_original": pair(shifted,shifted+1) if players!=6
                         else pair(nominees["least_future_exposed"],shifted),
        "two_low_exposure": pair(low[0],low[1]),
        "exposure_extremes": pair(low[0],next(s for s in high if s!=low[0])),
        "antipodal": pair(shifted,shifted+players//2),
        "after_spender_low": pair(spend_next,
                                  next(s for s in low if s!=spend_next)),
        "predecessor_low": pair(nominees["last_predecessor"],
                                next(s for s in low if s!=nominees["last_predecessor"])),
    }


def local_outcome(remaining, target, appointed):
    """Private physical labels for POST-GAME evaluation only."""
    copies = [h.count(target) for h in remaining]
    if sum(copies)!=2:
        raise AssertionError("not precisely two surviving target copies")
    claims = sum(int(copies[seat]>0) if seat in appointed
                 else int(copies[seat]==2)
                 for seat in range(len(copies)))
    return ("silent" if claims==0 else
            "unique" if claims==1 else "collision")


def audit(players, physical, trace, won):
    """Returns audit labels; never returns private hands to a live policy."""
    if not eligible(players,trace):
        return None
    cut = CUT[players]
    target = trace[cut][0]
    prefix = trace[:cut]
    remaining = [list(h) for h in physical]
    for _,moves,_ in prefix:
        for seat,value in moves:
            remaining[seat].remove(value)
    assert tuple(map(len,remaining)) == (
        (3,3,2,2) if players==4 else (3,)*players
    )
    proposed = public_pairs(players,target,prefix)
    if tuple(proposed)!=MODES:
        raise AssertionError("modified frozen nominations")
    outcomes = {}
    for mode,appointed in proposed.items():
        if len(set(appointed))!=2 or any(not 0<=s<players for s in appointed):
            raise AssertionError("invalid public appointments")
        label=local_outcome(remaining,target,appointed)
        g=geometry(players,appointed)
        outcomes[mode]=(label,g["counts"]["collision"]/g["total"])
    return {"outcomes":outcomes,"source_won":bool(won)}


def cohort(players,start,n=None):
    if players not in SEEDS or start not in SEEDS[players]:
        raise ValueError("only registered H273 FOUR/FIVE/SIX cohorts")
    if n is None:
        n=GAMES[players]
    if not 1<=n<=GAMES[players]:
        raise ValueError("do not expand predefined cohort")
    counts=Counter()
    examples={}
    risk_total={mode:0.0 for mode in MODES}
    for k in range(n):
        seed=start+k
        hands=deal(players,Random(seed))
        if tuple(map(len,hands))!=SIZES[players]:
            raise AssertionError("original-deck unequal one-card deal violated")
        won,trace=play(hands,champion_standard(players),
                       Random(seed+10000000),trace=True,cards_per_turn=1)
        if (independent_replay(hands,trace)>10)!=won:
            raise AssertionError(("independent original physical replay failed",seed))
        counts["games"]+=1
        counts["champion_wins"]+=int(won)
        diagnosis=audit(players,hands,trace,won)
        if diagnosis is None:
            continue
        counts["triggered"]+=1
        counts["triggered_champion_losses"]+=int(not won)
        for mode,(outcome,risk) in diagnosis["outcomes"].items():
            counts[mode+"_"+outcome]+=1
            risk_total[mode]+=risk
            if not won:
                counts[mode+"_defeat_"+outcome]+=1
            examples.setdefault(mode+"_"+outcome,seed)
        if (k+1)%100==0:
            print("H273_PROGRESS",players,start,k+1,flush=True)
    result={"players":players,"start":start,"games":n,
            "counts":dict(sorted(counts.items())),
            "expected_uniform_collisions":{m:round(v,6)
                                           for m,v in risk_total.items()},
            "witnesses":examples}
    print("H273_COMPLETE",json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(4,5,6))
    p.add_argument("start",type=int)
    p.add_argument("n",nargs="?",type=int)
    args=p.parse_args()
    cohort(args.players,args.start,args.n)
