"""H391 new original FIVE/SIX/FOUR early Hall time-window actionability census.

No changed-policy victories claimed. Only private/public candidate information,
plus complete original physical deal used by the OFFLINE experiment simulator.
"""
import argparse
import json
from collections import Counter
from random import Random

from game import deal,play
from final_round_reservation import independent_replay
from h382_rank_slot_certificate_standard import (
    monopolized_necessary,saturated_forced)
from h389_early_slot_census import opening
from h390_private_time_windows import private_certificate
from standard_champions import champion_standard, pre_h395_four

CUT={4:4,5:3,6:2}
ROWS={4:7,5:6,6:5}
SEEDS={4:(20402900000,20402920000),
       5:(20403000000,20403020000),
       6:(20403100000,20403120000)}
GAMES=10000
FIELDS=("window_impossible","window_forced","window_changed",
        "window_novel_change","strict_any","strict_changed",
        "near_tight","won_before_cut")

def cohort(players,start,games=GAMES,audit=12):
    if players not in SEEDS or start not in SEEDS[players]:
        raise ValueError("H391 only frozen original 4/5/6 early blocks")
    if not 2<=games<=GAMES or not 0<=audit<=games:
        raise ValueError("H391 only valid audit/count")
    m=ROWS[players]-CUT[players]
    assert m==3
    sizes=(8,8,7,7) if players==4 else (30//players,)*players
    champion=(pre_h395_four() if players==4 else champion_standard(players))
    flags={key:bytearray(games) for key in FIELDS}
    stats=Counter()
    first={}
    for i in range(games):
        seed=start+i
        physical=deal(players,Random(seed))
        assert tuple(map(len,physical))==sizes
        assert Counter(v for h in physical for v in h)==Counter({
            v:3 for v in range(1,11)})
        public,remaining,target,rng=opening(physical,champion,players,
                                            CUT[players],seed)
        if i<audit:
            won,complete=play(physical,champion,Random(seed+10000000),
                              cards_per_turn=1,trace=True)
            assert complete[:len(public)]==public
            assert (independent_replay(physical,complete)>10)==won
            assert all(tuple(s for s,_v in moves)==tuple(range(players))
                       for _t,moves,_u in complete)
            assert len(complete)<=ROWS[players]
        if target>10:
            flags["won_before_cut"][i]=1
            continue
        assert len(public)==CUT[players]
        event=dict.fromkeys(FIELDS,False)
        for seat,hand in enumerate(remaining):
            mandatory=monopolized_necessary(hand,target,public)
            cert=private_certificate(target,mandatory,players,m)
            strict=saturated_forced(hand,target,public,players)
            assert (strict is not None)==(len(mandatory)==m)
            if len(mandatory)>=m-1:
                event["near_tight"]=True
                stats["near_tight_seat_events"]+=1
            if strict is not None:
                event["strict_any"]=True
                stats["strict_seat_events"]+=1
            if cert["status"]=="impossible":
                event["window_impossible"]=True
                stats["window_impossible_seat_events"]+=1
                first.setdefault("first_private_impossibility",dict(
                    seed=seed,seat=seat,target=target,
                    certified=mandatory,public=public))
                continue
            if cert["status"]=="forced":
                event["window_forced"]=True
                stats["window_forced_seat_events"]+=1
                action=champion(tuple(hand),target,public,seat,rng)
                assert action in hand and cert["forced_now"] in hand
                if action!=cert["forced_now"]:
                    event["window_changed"]=True
                    stats["window_changed_seat_events"]+=1
                    first.setdefault("first_window_change",dict(
                        seed=seed,seat=seat,target=target,
                        certified=mandatory,champion_choice=action,
                        forced=cert["forced_now"],public=public))
                    if len(mandatory)<m:
                        event["window_novel_change"]=True
                        stats["window_novel_changed_seat_events"]+=1
                        first.setdefault("first_novel_change",dict(
                            seed=seed,seat=seat,target=target,
                            certified=mandatory,champion_choice=action,
                            forced=cert["forced_now"],public=public))
            if strict is not None:
                normal=champion(tuple(hand),target,public,seat,rng)
                assert normal in hand
                if normal!=strict:
                    event["strict_changed"]=True
                    stats["strict_changed_seat_events"]+=1
        for key in FIELDS:
            flags[key][i]=int(event[key])
            stats[key+"_deals"]+=int(event[key])
        if (i+1)%2000==0:
            print("H391_PROGRESS",players,start,i+1,flush=True)
    out=dict(experiment="H391",players=players,start=start,games=games,
             correct_original_deal_and_public_seat_rules=True,
             independent_full_game_replay_sample=audit,
             counts=dict(stats),
             binary_flags_hex={key:bytes(v).hex() for key,v in flags.items()},
             first_witnesses=first,
             caveat="Only early strict/interval opportunity ceilings; not playable changed-opening Bayesian strategy, nor whole-game victories")
    print("H391_COMPLETE "+json.dumps(out,sort_keys=True),flush=True)
    return out

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--players",type=int,required=True,choices=(4,5,6))
    p.add_argument("--start",type=int,required=True)
    p.add_argument("--games",type=int,default=GAMES)
    p.add_argument("--audit",type=int,default=12)
    args=p.parse_args()
    cohort(args.players,args.start,args.games,args.audit)
