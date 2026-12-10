"""H383 retrospective anatomy of H382 safe-but-unrewarded terminal changes.

Diagnoses ONLY after complete legal H382 games. The offline full residual
hands are NEVER supplied to the acting policy. Exact single-seat
counterfactuals freeze the other first-row actions and, for FIVE/SIX,
play the forced last row.
"""
import argparse
import json
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h134_prefix_ceiling_standard import advance, omniscient_two_rounds, missing_rank_certificate
from h382_rank_slot_certificate_standard import (
    CUT, ROUNDS, SEED_BASE, H382SafeOverlay, first_divergence)
from standard_champions import champion_standard


def residual_after(original, prefix):
    remaining=[list(h) for h in original]
    for _t,moves,_u in prefix:
        for seat,v in moves:
            assert v in remaining[seat]
            remaining[seat].remove(v)
    return tuple(tuple(h) for h in remaining)


def one_seat_repair(players,target,residual,baseline_row):
    """OFFLINE: can changing JUST ONE seat's action win, others unchanged?"""
    old=dict(baseline_row)
    assert tuple(old)==tuple(range(players))
    repair=[]
    for seat in range(players):
        for alternative in sorted(set(residual[seat])-{old[seat]}):
            chosen=old.copy()
            chosen[seat]=alternative
            after=advance(target,chosen.values())
            if after>10:
                repair.append((seat,alternative))
                continue
            if players==4:
                continue   # no eighth FOUR row
            hands=[list(h) for h in residual]
            for s,v in chosen.items():
                hands[s].remove(v)
            last=[h[0] for h in hands if h]
            if advance(after,last)>10:
                repair.append((seat,alternative))
    return tuple(repair)


def cohort(players,start,n=300,audit=300):
    if players not in CUT or start not in (
        SEED_BASE[players],SEED_BASE[players]+10000
    ) or not 2<=n<=300 or not 0<=audit<=n:
        raise ValueError("only already allocated H382 development deals")
    champion=champion_standard(players)
    guarded=H382SafeOverlay(players,"both",champion_standard(players))
    count=Counter()
    flags={x:bytearray(n) for x in (
        "champion","combined","changed","possible",
        "single_seat_fix","publicly_extinct")}
    examples={}
    for i in range(n):
        seed=start+i
        original=deal(players,Random(seed))
        wa,h0=play(original,champion,Random(seed+10000000),
                   cards_per_turn=1,trace=True)
        wb,h1=play(original,guarded,Random(seed+10000000),
                   cards_per_turn=1,trace=True)
        flags["champion"][i]=int(wa)
        flags["combined"][i]=int(wb)
        assert not wa or wb
        if i<audit:
            assert (independent_replay(original,h0)>10)==wa
            assert (independent_replay(original,h1)>10)==wb
        div=first_divergence(h0,h1)
        if div is not None:
            assert div==CUT[players] and not wa
            count["changed"]+=1
            flags["changed"][i]=1
            public=h0[:div]
            rem=residual_after(original,public)
            target=h0[div][0]
            possible=bool(omniscient_two_rounds(target,rem))
            extinct=missing_rank_certificate(target,public)
            assert not extinct or not possible
            single=one_seat_repair(players,target,rem,h0[div][1])
            assert not single or possible
            count["changed_physical_possible"]+=int(possible)
            count["changed_public_extinct"]+=int(extinct)
            count["changed_not_extinct_but_impossible"]+=int(
                not extinct and not possible)
            count["changed_physically_possible_one_seat_fix"]+=int(
                bool(single))
            count["changed_physically_possible_only_multiseat"]+=int(
                possible and not single)
            count["changed_with_two_or_more_changed_seats"]+=int(
                sum(a!=b for a,b in zip(h0[div][1],h1[div][1]))>1)
            flags["possible"][i]=int(possible)
            flags["single_seat_fix"][i]=int(bool(single))
            flags["publicly_extinct"][i]=int(extinct)
            if possible:
                examples.setdefault("first_changed_physically_possible",seed)
                if single:
                    examples.setdefault("first_changed_one_seat_repair",{
                        "seed":seed,"repairs":single})
                else:
                    examples.setdefault("first_changed_multiseat_only",seed)
            else:
                examples.setdefault("first_changed_physically_impossible",seed)
        count["champion_wins"]+=int(wa)
        count["combined_wins"]+=int(wb)
        if (i+1)%100==0:
            print("H383_PROGRESS",players,start,i+1,flush=True)
    assert count["changed"]==(count["changed_physical_possible"]+
                               count["changed_public_extinct"]+
                               count["changed_not_extinct_but_impossible"])
    assert count["changed_physical_possible"]==(
        count["changed_physically_possible_one_seat_fix"]+
        count["changed_physically_possible_only_multiseat"])
    result=dict(experiment="H383",players=players,start=start,games=n,
         physical_original_deals=True,source_independent_replay=(audit==n),
         counts=dict(sorted(count.items())),witnesses=examples,
         per_deal_flags_hex={k:bytes(v).hex() for k,v in flags.items()},
         interpretation="Retrospective OFFLINE perfect-information diagnosis of prior H382 development deals; NOT a playable oracle, no virgin holds, no THREE")
    print("H383_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__=="__main__":
    a=argparse.ArgumentParser()
    a.add_argument("--players",type=int,choices=tuple(CUT),required=True)
    a.add_argument("--start",type=int,required=True)
    a.add_argument("--games",type=int,default=300)
    a.add_argument("--audit",type=int,default=300)
    z=a.parse_args()
    cohort(z.players,z.start,z.games,z.audit)
