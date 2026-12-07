"""H243: natural incidence of resource-neutral public obsolete-card channels.

This is a POST-GAME observational auditor, NOT a new game policy. Champion
actions use only their own hand and the public history; the auditor reads
complete physical hands solely AFTER the frozen champion has finished.

The strict two-round swap certificate preserves both target trajectories for
fixed other-seat choices and preserves the two-round residual multiset. It
does NOT prove benefit, public decodability, or safety when other players
react to the communicated action.
"""
import argparse
import json
from collections import Counter
from random import Random

from final_round_reservation import independent_replay
from game import deal, play
from standard_champions import champion_standard

SIZES = {4:(8,8,7,7), 5:(6,)*5, 6:(5,)*6}
ROUNDS = {4:(4,5), 5:(2,3), 6:(1,2,3)}
STARTS = {
    4:(1741400000,1742400000),
    5:(1741500000,1742500000),
    6:(1741600000,1742600000),
}
MAX_GAMES = {4:400,5:400,6:300}


def advance(target, values):
    """Independent check of original simultaneous singleton counting."""
    c=Counter(values)
    while target<=10 and c[target]==1:
        target+=1
    return target


def residual_at(hands, prefix):
    """Audit private residuals by consuming ONLY actually public moves."""
    remaining=[list(h) for h in hands]
    for _before, moves, _after in prefix:
        for seat, rank in moves:
            remaining[seat].remove(rank)
    return tuple(tuple(h) for h in remaining)


def private_monopolies(own, public_spent, target):
    """Computable from ONE hand and public spent ranks, with no hidden leak."""
    personal=Counter(own)
    return tuple(v for v in range(target,11)
                 if personal[v]>0 and personal[v]+public_spent[v]==3)


def reversible_swap(history, round_no, seat):
    """Prove two consecutive actual obsolete cards can switch order locally.

    Merely knowing the swap doesn't guarantee communication is decodable.
    The rest of the team's following decisions might react to the first
    choice, so this does not simulate a modified policy.
    """
    if round_no+1>=len(history):
        return False
    target, moves, after=history[round_no]
    target2, moves2, after2=history[round_no+1]
    prev=dict(moves); nxt=dict(moves2)
    if seat not in prev or seat not in nxt:
        return False
    a,b=prev[seat],nxt[seat]
    if a==b or not (a<target and b<target):
        return False
    if target2!=after:
        raise AssertionError("broken actual public history")
    alt1=[b if s==seat else v for s,v in moves]
    alt2=[a if s==seat else v for s,v in moves2]
    if advance(target, [v for _s,v in moves])!=after:
        raise AssertionError("bad first actual advance")
    if advance(target2,[v for _s,v in moves2])!=after2:
        raise AssertionError("bad second actual advance")
    # Both cards are < target, hence neither altered row can count them;
    # a two-round rank multiset exchange also preserves the residual hand.
    if advance(target,alt1)!=after or advance(after,alt2)!=after2:
        raise AssertionError("false resource-neutral channel certificate")
    if Counter((a,b))!=Counter((b,a)):
        raise AssertionError("changed residual resources")
    return True


def inspect_game(players, hands, history, won):
    """Postgame tally, one-card physical/legal checks and concrete witnesses."""
    stats=Counter()
    flags=set()
    stats["games"]=1
    stats["actual_wins"]=int(won)
    original=Counter(x for h in hands for x in h)
    if original!=Counter({v:3 for v in range(1,11)}):
        raise AssertionError("nonoriginal 30-card deck")
    if tuple(map(len,hands))!=SIZES[players]:
        raise AssertionError("wrong STANDARD active schedule")
    if bool(independent_replay(hands,history)>10)!=bool(won):
        raise AssertionError("independent original replay mismatch")
    for r,(target,moves,after) in enumerate(history):
        if tuple(s for s,_ in moves)!=tuple(
                s for s,n in enumerate(SIZES[players]) if n>r):
            raise AssertionError("not one choice per active seat")
        if advance(target,[v for _s,v in moves])!=after:
            raise AssertionError("counting rule violated")
        if r not in ROUNDS[players]:
            continue
        stats["observed_rounds"]+=1
        own_residuals=residual_at(hands,history[:r])
        spent=Counter(v for _t,ms,_a in history[:r] for _s,v in ms)
        for seat,value in moves:
            if len(own_residuals[seat])<2:
                continue
            stats["eligible_seat_rounds"]+=1
            own=own_residuals[seat]
            if value not in own:
                raise AssertionError("selected nonowned rank")
            obsolete=sorted(set(v for v in own if v<target))
            monopolies=private_monopolies(own,spent,target)
            candidate=len(obsolete)>=2
            one_round=candidate and value<target
            swap=reversible_swap(history,r,seat)
            if swap and not one_round:
                raise AssertionError("swap with no obsolete alternative")
            stats["candidate_seat_rounds"]+=int(candidate)
            stats["one_round_alternatives"]+=int(one_round)
            stats["reversible_swap_slots"]+=int(swap)
            stats["monopoly_candidate_slots"]+=int(candidate and bool(monopolies))
            stats["monopoly_swap_slots"]+=int(swap and bool(monopolies))
            stats["rotating_monopoly_swap_slots"]+=int(
                swap and any((v-1+r)%players==seat for v in monopolies))
            stats["holding_10_candidate_slots"]+=int(candidate and 10 in own)
            stats["holding_10_swap_slots"]+=int(swap and 10 in own)
            stats[f"round_{r}_eligible"]+=1
            stats[f"round_{r}_candidates"]+=int(candidate)
            stats[f"round_{r}_reversible"]+=int(swap)
            if candidate:flags.add("candidate")
            if one_round:flags.add("one_round")
            if swap:flags.add("swap")
            if monopolies and candidate:flags.add("monopoly_candidate")
            if monopolies and swap:flags.add("monopoly_swap")
            if swap and any((v-1+r)%players==seat for v in monopolies):
                flags.add("rotating_monopoly_swap")
            if "10" not in flags and 10 in own and swap:flags.add("ten_swap")
            if candidate and not swap:flags.add("candidate_without_swap")
            if monopolies and not swap:flags.add("monopoly_without_swap")
    for flag in flags:
        stats["games_with_"+flag]+=1
        if won:stats["winning_games_with_"+flag]+=1
        else:stats["losing_games_with_"+flag]+=1
    if "candidate" not in flags:
        stats["games_with_no_candidate"]+=1
        flags.add("no_candidate")
    if "swap" not in flags:
        stats["games_with_no_swap"]+=1
        flags.add("no_swap")
    return stats,flags


def cohort(players,start,count=None):
    """Precommitted independent physical-deal champion cohorts, by count."""
    if players not in SIZES or start not in STARTS[players]:
        raise ValueError("unregistered STANDARD count or seed block")
    if count is None:
        count=MAX_GAMES[players]
    if not 2<=count<=MAX_GAMES[players]:
        raise ValueError("outside frozen cohort limits")
    stats=Counter()
    witnesses={}
    for k in range(count):
        seed=start+k
        hands=deal(players,Random(seed))
        champion=champion_standard(players)
        won,history=play(hands,champion,Random(seed+10000000),
                         trace=True,cards_per_turn=1)
        increment,flags=inspect_game(players,hands,history,won)
        stats.update(increment)
        for f in sorted(flags):
            witnesses.setdefault(f,seed)
        if (k+1)%100==0:
            print("H243_PROGRESS",players,start,k+1,flush=True)
    assert stats["games"]==count
    assert stats["games_with_candidate"]+stats["games_with_no_candidate"]==count
    assert stats["games_with_swap"]+stats["games_with_no_swap"]==count
    assert stats["games_with_swap"]<=stats["games_with_one_round"]<=stats["games_with_candidate"]
    assert stats["reversible_swap_slots"]<=stats["one_round_alternatives"]
    out=dict(players=players,seed_start=start,games=count,
             counts=dict(sorted(stats.items())),first_seed_witnesses=witnesses)
    print("H243_COMPLETE "+json.dumps(out,sort_keys=True),flush=True)
    return out


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(4,5,6))
    p.add_argument("start",type=int)
    p.add_argument("count",type=int,nargs="?")
    a=p.parse_args()
    cohort(a.players,a.start,a.count)
