"""H249: publicly attributable ONE-SIDED low-rank claim, original 4/5/6 census.

This is an observational original-game study plus frozen-other one-round
counterfactuals, NOT an adaptive full-game strategy or a victory comparison.
"""
import argparse, json
from collections import Counter
from itertools import combinations
from math import comb
from random import Random
from game import deal, play
from standard_champions import champion_standard
from final_round_reservation import independent_replay
from h245_one_round_channel import SIZES, advance, remaining_after
from h246_one_round_erasure import sender_action, receiver_decode

SENDER=0
STARTS={4:(1751600000,1752600000),5:(1751700000,1752700000),
        6:(1751800000,1752800000)}
GAMES={4:300,5:300,6:400}

def pulse_action(own,target,baseline,bit):
    """Own-hand-only: rank 1 proves private bit true, all else ambiguous."""
    if target<3 or not own or baseline not in own or bit not in (0,1):
        raise ValueError("invalid pulse input")
    if bit and 1 in own:
        return 1
    if baseline!=1:
        return baseline
    choices=sorted(v for v in set(own) if v!=1)
    if not choices:
        raise AssertionError("at least four cards, at most two ones")
    obsolete=[v for v in choices if v<target]
    return obsolete[0] if obsolete else choices[0]

def pulse_decode(value,target):
    if target<3: raise ValueError("must count initial 1 and 2")
    return int(value==1)

def h247_sender_reference(own,target,baseline):
    """H247's actual sender action without changing the other seats."""
    if 1 in own and 2 in own:
        return sender_action(own,target,int(target in own))
    if baseline>=3: return baseline
    return sender_action(own,target,int(target in own))

def policy_blind_exact(players):
    """Exhaustively audit one-vs-two obsolete markers, NOT posterior odds."""
    sizes=SIZES[players]
    labels=tuple(i for i,s in enumerate(sizes) for _ in range(s-1))
    n,m=len(labels),sizes[0]-1
    all_cases=any1=pair=0
    for a in combinations(range(n),2):
        slots1={labels[i] for i in a}
        used=set(a)
        for b in combinations((i for i in range(n) if i not in used),2):
            slots2={labels[i] for i in b}
            all_cases+=1
            any1+=int(0 in slots1)
            pair+=int(0 in slots1 and 0 in slots2)
    p1=1-comb(n-m,2)/comb(n,2)
    p12=1-2*comb(n-m,2)/comb(n,2)+comb(n-m,4)/comb(n,4)
    assert abs(any1/all_cases-p1)<1e-14
    assert abs(pair/all_cases-p12)<1e-14
    return dict(slots=n,sender_slots=m,total=all_cases,one=any1,
                pair=pair,one_rate=p1,pair_rate=p12,ratio=p1/p12)

def inspect(players,hands,won,history):
    stats=Counter(games=1,champion_wins=int(won))
    first={}
    if tuple(map(len,hands))!=SIZES[players]:
        raise AssertionError("STANDARD unequal/equal active hands")
    if Counter(v for h in hands for v in h)!=Counter({v:3 for v in range(1,11)}):
        raise AssertionError("not original physical 30")
    if bool(independent_replay(hands,history)>10)!=bool(won):
        raise AssertionError("independent outcome")
    for r,(t,moves,after) in enumerate(history):
        expected=tuple(i for i,h in enumerate(hands) if len(h)>r)
        if tuple(i for i,_ in moves)!=expected:
            raise AssertionError("attributed one-card active schedule")
        if advance(t,(v for _,v in moves))!=after:
            raise AssertionError("independent singleton count")
    if len(history)<2 or history[1][0]<3:
        return stats,first
    stats["qualified"]+=1
    t,row,after=history[1]
    own=remaining_after(hands,history[:1])[0]
    actual=dict(row)[0]
    bit=int(t in own)
    pulse=pulse_action(own,t,actual,bit)
    pair=h247_sender_reference(own,t,actual)
    if pulse not in own or pair not in own:
        raise AssertionError("counterfactual not privately physical")
    if pulse_decode(pulse,t)!=int(bool(bit and 1 in own)):
        raise AssertionError("false-positive one-sided certificate")
    full_pair=1 in own and 2 in own
    if receiver_decode(pair,t)!=(bit if full_pair else None):
        raise AssertionError("H247 erasure falsely authenticated")
    counters={
        "sender_has_1": int(1 in own),
        "sender_has_1_2": int(full_pair),
        "sender_has_target":bit,
        "positive_pulses":int(bit and 1 in own),
        "authenticated_H247_bits":int(full_pair),
        "extra_positive_without_pair":int(bit and 1 in own and not full_pair),
        "pulse_changed_action":int(pulse!=actual),
        "H247_changed_action":int(pair!=actual),
        "pulse_forced_useful":int(actual<t<=pulse),
        "H247_forced_useful":int(actual<t<=pair),
        "pulse_baseline_false_positive_suppressed":int(not bit and actual==1),
        "H247_erasure":int(not full_pair),
    }
    def changed_after(value):
        return advance(t,(value if i==0 else v for i,v in row))
    pulse_after=changed_after(pulse)
    pair_after=changed_after(pair)
    counters.update({
        "pulse_changed_target":int(pulse_after!=after),
        "H247_changed_target":int(pair_after!=after),
        "pulse_improved_target":int(pulse_after>after),
        "pulse_worsened_target":int(pulse_after<after),
        "H247_improved_target":int(pair_after>after),
        "H247_worsened_target":int(pair_after<after),
    })
    prefix="winning_" if won else "losing_"
    for key in ("positive_pulses","authenticated_H247_bits",
                "pulse_forced_useful","H247_forced_useful"):
        counters[prefix+key]=counters[key]
    stats.update(counters)
    for key in ("extra_positive_without_pair","pulse_forced_useful",
                "H247_forced_useful","pulse_changed_target"):
        if counters[key]:
            first[key]=dict(target=t,baseline=actual,pulse=pulse,
                            h247_pair=pair,after=pulse_after)
    return stats,first

def cohort(players,start,games):
    if players not in STARTS or start not in STARTS[players] or not 2<=games<=GAMES[players]:
        raise ValueError("unregistered experiment")
    stats=Counter();witnesses={}
    for i in range(games):
        seed=start+i
        hands=deal(players,Random(seed))
        won,history=play(hands,champion_standard(players),
                         Random(seed+10000000),trace=True,cards_per_turn=1)
        counts,first=inspect(players,hands,won,history)
        stats.update(counts)
        for key,entry in first.items():
            witnesses.setdefault(key,dict(seed=seed,**entry))
        if (i+1)%50==0:
            print("H249_PROGRESS",players,start,i+1,flush=True)
    if stats["games"]!=games:
        raise AssertionError("lost games")
    result=dict(players=players,start=start,games=games,
                counts=dict(sorted(stats.items())),first_witnesses=witnesses,
                policy_blind_reference=policy_blind_exact(players))
    print("H249_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("players",type=int,choices=(4,5,6))
    parser.add_argument("start",type=int)
    parser.add_argument("games",type=int)
    args=parser.parse_args()
    cohort(args.players,args.start,args.games)
