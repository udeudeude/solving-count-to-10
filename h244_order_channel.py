"""H244: zero-error TWO-round obsolete-order channel and deadline census.

Source-engine observational audit of prior champion games, not a new strategy.
The private sender can encode a bit by ordering any two distinct obsolete ranks;
the public receiver can decode by comparing their attributable successive plays,
without needing to know which ranks the sender held. All other moves are held
fixed when certifying resource-neutrality. No postdeal messages occur.
"""
import argparse
import json
from collections import Counter
from itertools import product
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard

SIZES = {4:(8,8,7,7), 5:(6,)*5, 6:(5,)*6}
STARTS = {4:(1743400000,1744400000),
          5:(1743500000,1744500000),
          6:(1743600000,1744600000)}
LIMITS = {4:250,5:250,6:180}


def advance(target, moves):
    counts = Counter(moves)
    while target <= 10 and counts[target] == 1:
        target += 1
    return target


def encode_pair(pair, bit):
    """Canonical globally decodable bit, despite unknown private pair support."""
    if bit not in (0,1) or len(pair) != 2:
        raise ValueError("need two ranks and a single bit")
    a,b = sorted(pair)
    if a == b or not all(isinstance(x,int) and 1 <= x <= 10 for x in (a,b)):
        raise ValueError("two distinct physical ranks required")
    return (b,a) if bit else (a,b)


def decode_pair(first, second, first_target):
    """Return bit or erasure. Publicly attributable rank order is sufficient."""
    if not isinstance(first,int) or not isinstance(second,int):
        return None
    if first == second or min(first,second) < 1 or max(first,second) >= first_target:
        return None
    return int(first > second)


def residual(hands, history, until):
    remaining = [list(h) for h in hands]
    for _before,moves,_after in history[:until]:
        for seat,rank in moves:
            remaining[seat].remove(rank)
    return remaining


def monopoly_certificate(own, public_spent, target):
    """Only the sender's own cards and already publicly exposed cards."""
    c=Counter(own)
    return any(v >= target and c[v] > 0 and c[v]+public_spent[v] == 3
               for v in range(1,11))


def swap_slots(history, round_no):
    """Observable (seat, earlier rank, later rank) of safe two-round swaps."""
    if round_no+1 >= len(history):
        return ()
    target, row, after = history[round_no]
    target2, row2, after2 = history[round_no+1]
    if after != target2:
        raise AssertionError("broken public target continuity")
    following=dict(row2)
    slots=[]
    for seat,a in row:
        if seat not in following:
            continue
        b=following[seat]
        if a != b and a < target and b < target:
            if decode_pair(a,b,target) is None:
                raise AssertionError("decoder erased valid pair")
            slots.append((seat,a,b))
    return tuple(slots)


def verify_simultaneous_swaps(history, round_no, slots):
    """Exhaust ALL choices of up to 6 simultaneous sender bits.

    The paired decisions at both rounds are physically reachable under
    preagreed private policies, but other seats are frozen for this local
    certificate; downstream champion behavior is NOT guaranteed unchanged.
    """
    if not slots:
        return 0
    target,row,after=history[round_no]
    target2,row2,after2=history[round_no+1]
    original1=dict(row)
    original2=dict(row2)
    for bits in product((0,1),repeat=len(slots)):
        first=original1.copy()
        second=original2.copy()
        for (seat,a,b),bit in zip(slots,bits):
            x,y=encode_pair((a,b),bit)
            first[seat],second[seat]=x,y
            assert decode_pair(x,y,target)==bit
        if advance(target,first.values())!=after:
            raise AssertionError("signal changed first counting step")
        if advance(target2,second.values())!=after2:
            raise AssertionError("signal changed second counting step")
        for seat,a,b in slots:
            if Counter((first[seat],second[seat]))!=Counter((a,b)):
                raise AssertionError("resource loss")
    return 2**len(slots)


def max_disjoint(seat_intervals):
    """Greedy exact maximum for fixed-length two-round windows per sender."""
    last_end=-1
    chosen=[]
    for r in sorted(seat_intervals):
        if r > last_end:
            chosen.append(r)
            last_end=r+1
    return tuple(chosen)


def inspect(players, hands, history, won):
    if players not in SIZES or tuple(map(len,hands)) != SIZES[players]:
        raise AssertionError("incorrect one-card hand sizes")
    if Counter(v for h in hands for v in h)!=Counter({v:3 for v in range(1,11)}):
        raise AssertionError("nonphysical deck")
    if (independent_replay(hands,history)>10)!=won:
        raise AssertionError("different original-engine replay outcome")
    length=max(SIZES[players])
    before=1
    for r,(target,moves,after) in enumerate(history):
        if target!=before or after!=advance(target,(v for _,v in moves)):
            raise AssertionError("invalid original singleton-count transition")
        if tuple(s for s,_ in moves)!=tuple(s for s,n in enumerate(SIZES[players]) if n>r):
            raise AssertionError("inactive seat or two-card move in STANDARD")
        before=after

    stats=Counter(games=1,actual_wins=int(won))
    intervals={seat:[] for seat in range(players)}
    flags=set()
    witnesses={}
    prethird=length-3
    prepenultimate=length-2
    for r in range(len(history)-1):
        slots=swap_slots(history,r)
        checks=verify_simultaneous_swaps(history,r,slots)
        stats["exhaustive_assignment_checks"]+=checks
        stats["all_pairs"]+=len(slots)
        stats["max_concurrent_pairs"]=max(stats["max_concurrent_pairs"],len(slots))
        remaining=residual(hands,history,r)
        spent=Counter(v for _t,ms,_a in history[:r] for _s,v in ms)
        for seat,a,b in slots:
            assert a in remaining[seat] and b in remaining[seat]
            intervals[seat].append(r)
            for name,condition in (
                ("any_bit",True),
                ("before_third_last",r+1<prethird),
                ("before_penultimate",r+1<prepenultimate),
                ("ten_sender",10 in remaining[seat]),
                ("monopoly_sender",monopoly_certificate(remaining[seat],spent,history[r][0])),
            ):
                if condition:
                    flags.add(name)
                    stats["slots_"+name]+=1
                    witnesses.setdefault(name,(r,seat,a,b,history[r][0]))
            if 10 in remaining[seat] and r+1<prethird:
                flags.add("early_ten_sender")
                stats["slots_early_ten_sender"]+=1
                witnesses.setdefault("early_ten_sender",(r,seat,a,b,history[r][0]))
    capacity=sum(len(max_disjoint(x)) for x in intervals.values())
    stats["max_disjoint_bits"]+=capacity
    if capacity>=2:flags.add("at_least_two_bits")
    for f in flags:
        stats["games_"+f]+=1
        stats[("winning_" if won else "losing_")+f]+=1
    return stats,witnesses


def cohort(players,start,games):
    if players not in STARTS or start not in STARTS[players] or not 2<=games<=LIMITS[players]:
        raise ValueError("invalid preregistered count, start, or cohort size")
    result=Counter()
    first={}
    for k in range(games):
        seed=start+k
        hands=deal(players,Random(seed))
        won,history=play(hands,champion_standard(players),
                         Random(seed+10000000),trace=True,cards_per_turn=1)
        stats,witnesses=inspect(players,hands,history,won)
        result.update(stats)
        for key,detail in witnesses.items():
            first.setdefault(key,dict(seed=seed,round=detail[0],seat=detail[1],
                                      cards=list(detail[2:4]),target=detail[4]))
        if (k+1)%50==0:
            print("H244_PROGRESS",players,start,k+1,flush=True)
    assert result["games"]==games
    assert result["games_before_third_last"]<=result["games_before_penultimate"]
    if players==6:
        assert result["slots_before_third_last"]==0  # r=0 cannot have obsolete pairs
    output=dict(players=players,start=start,games=games,counts=dict(sorted(result.items())),
                first_witnesses=first)
    print("H244_COMPLETE "+json.dumps(output,sort_keys=True),flush=True)
    return output


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(4,5,6))
    p.add_argument("start",type=int)
    p.add_argument("games",type=int)
    a=p.parse_args()
    cohort(a.players,a.start,a.games)
