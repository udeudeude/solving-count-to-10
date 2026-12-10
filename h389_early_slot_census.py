"""H389 original-deck FIVE/SIX early strict/near-tight private slot census.

No altered-playing policy, no posterior transplantation, no hidden opponent
hands passed to live decision functions. This audit measures potential only.
"""
import argparse
import json
from collections import Counter
from random import Random

from game import deal,play
from final_round_reservation import independent_replay
from h382_rank_slot_certificate_standard import monopolized_necessary,saturated_forced
from standard_champions import champion_standard

CUT={5:3,6:2}
ROUNDS={5:6,6:5}
STARTS={5:(20402700000,20402720000),
        6:(20402800000,20402820000)}
GAMES=10000

def opening(original,champion,players,cut,seed):
    """Identical original player-choice signature to game.play, stopping at cut."""
    hands=[list(h) for h in original]
    target=1
    history=[]
    rng=Random(seed+10000000)
    for _round in range(cut):
        if target>10:
            break
        moves=[]
        for seat,hand in enumerate(hands):
            assert hand
            choice=champion(tuple(hand),target,tuple(history),seat,rng)
            assert isinstance(choice,int) and choice in hand
            moves.append((seat,choice))
        for seat,card in moves:
            hands[seat].remove(card)
        counts=Counter(v for _seat,v in moves)
        old=target
        while target<=10 and counts[target]==1:
            target+=1
        history.append((old,tuple(moves),target))
    return tuple(history),tuple(tuple(h) for h in hands),target,rng

def cohort(players,start,games=GAMES,audit=12):
    if players not in STARTS or start not in STARTS[players]:
        raise ValueError("registered FIVE/SIX seeds only")
    if not 2<=games<=GAMES or not 0<=audit<=games:
        raise ValueError("registered game/audit size only")
    champion=champion_standard(players)
    cut=CUT[players]
    stats=Counter()
    flags={key:bytearray(games) for key in (
        "strict_any","strict_changed","near_tight_any",
        "near_tight_without_strict","early_win")}
    first={}
    for i in range(games):
        seed=start+i
        dealt=deal(players,Random(seed))
        assert tuple(map(len,dealt)) == (30//players,)*players
        assert Counter(v for h in dealt for v in h)==Counter({
            v:3 for v in range(1,11)})
        hist,rem,target,rng=opening(dealt,champion,players,cut,seed)
        if i<audit:
            _win,complete=play(dealt,champion,Random(seed+10000000),
                               cards_per_turn=1,trace=True)
            assert complete[:len(hist)]==hist
            assert (independent_replay(dealt,complete)>10)==_win
            assert all(tuple(s for s,_v in mv)==tuple(range(players))
                       for _t,mv,_u in complete)
        if target>10:
            flags["early_win"][i]=1
            stats["early_wins"]+=1
            continue
        assert len(hist)==cut
        strict=False
        changed=False
        near=False
        for seat,hand in enumerate(rem):
            necessary=monopolized_necessary(hand,target,hist)
            assert tuple(sorted(necessary))==necessary
            if len(necessary)>=2:
                near=True
                stats["near_tight_seat_events"]+=1
                first.setdefault("first_near_tight",seed)
            if len(necessary)==3:
                strict=True
                forced=saturated_forced(hand,target,hist,players)
                assert forced==necessary[0]
                prior=champion(tuple(hand),target,hist,seat,rng)
                assert prior in hand
                stats["strict_seat_events"]+=1
                if prior!=forced:
                    changed=True
                    stats["changed_seat_events"]+=1
                    first.setdefault("first_strict_change",dict(seed=seed,
                        seat=seat,target=target,private_mandatory=necessary,
                        former_champion_choice=prior,public_history=hist))
            elif len(necessary)>3:
                raise AssertionError("cannot privately monopolize more ranks than cards")
        flags["strict_any"][i]=int(strict)
        flags["strict_changed"][i]=int(changed)
        flags["near_tight_any"][i]=int(near)
        flags["near_tight_without_strict"][i]=int(near and not strict)
        stats["strict_deals"]+=int(strict)
        stats["changed_deals"]+=int(changed)
        stats["near_tight_deals"]+=int(near)
        stats["near_tight_non_strict_deals"]+=int(near and not strict)
        if (i+1)%2000==0:
            print("H389_PROGRESS",players,start,i+1,flush=True)
    result=dict(experiment="H389",players=players,start=start,games=games,
                original_30_card_physical_deck_verified=True,
                champion_identical_opening_audit=audit,
                stats=dict(stats),
                binary_flags_hex={k:bytes(v).hex() for k,v in flags.items()},
                first_witnesses=first,
                caveat="EXACT early opportunity/frequency audit only; not complete-game wins or changed-opening posterior")
    print("H389_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result

if __name__=="__main__":
    a=argparse.ArgumentParser()
    a.add_argument("--players",type=int,required=True,choices=(5,6))
    a.add_argument("--start",type=int,required=True)
    a.add_argument("--games",type=int,default=GAMES)
    a.add_argument("--audit",type=int,default=12)
    b=a.parse_args()
    cohort(b.players,b.start,b.games,b.audit)
