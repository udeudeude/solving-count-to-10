"""H279 RETROSPECTIVE omniscient schedule certificates (NOT a live strategy).

A found winning original-deck schedule is a constructive existence witness.
Unsuccessful heuristic search is NOT a proof of physical impossibility.
The oracle can inspect all hands ONLY AFTER the champion's game has finished.
This module must NEVER be imported into a live champion or opening policy.
"""
from collections import Counter
from dataclasses import dataclass
from math import exp
from random import Random
import argparse
import json

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard

COUNTS = (4, 5, 6)
STARTS = {4:(1981400000,1982400000),
          5:(1981500000,1982500000),
          6:(1981600000,1982600000)}
N = 80
RESTARTS = 6
STEPS = 2400


@dataclass(frozen=True)
class RetrospectiveSchedule:
    """A hindsight-only omniscient oracle. NOT a permissible live policy."""
    orders: tuple

    def __call__(self, hand, target, history, seat, rng):
        round_number = len(history)
        action = self.orders[seat][round_number]
        if action not in hand:
            raise AssertionError(("invalid hindsight physical schedule",seat,round_number,action))
        return action


def score(orders):
    """Independently compute exactly the simulator's rank-progress rule."""
    target=1
    singleton_rows=[]
    for turn in range(max(map(len,orders))):
        shown=Counter(hand[turn] for hand in orders if turn<len(hand))
        uniques=frozenset(v for v,n in shown.items() if n==1)
        singleton_rows.append(uniques)
        while target in uniques:
            target+=1
        if target>10:
            return 10, 160.0
    achieved=target-1
    # The small smooth term merely helps search escape equal-progress plateaus.
    # It cannot outweigh even one rank of genuine progress.
    future=sum(1.0/(v-target+1) for v in range(target,11)
               if any(v in row for row in singleton_rows))
    return achieved, 16.0*achieved+future


def find_certificate(physical,seed,restarts=RESTARTS,steps=STEPS):
    """Deterministic heuristic, never a completeness/optimality claim."""
    if len(physical) not in COUNTS:
        raise ValueError("primary STANDARD counts only")
    sizes=tuple(map(len,physical))
    expected=(8,8,7,7) if len(physical)==4 else (30//len(physical),)*len(physical)
    if sizes!=expected or Counter(x for h in physical for x in h)!=Counter({v:3 for v in range(1,11)}):
        raise AssertionError("invalid physical 30-card deal")
    rng=Random(seed+279000000)
    best=0
    best_orders=tuple(tuple(h) for h in physical)
    for restart in range(restarts):
        current=[list(h) for h in physical]
        if restart:
            for hand in current:
                rng.shuffle(hand)
        else:
            for hand in current:
                hand.sort()
        progress,fitness=score(current)
        if progress>best:
            best,best_orders=progress,tuple(tuple(h) for h in current)
        if progress==10:
            return best_orders,best
        for step in range(steps):
            target=progress+1
            if rng.random()<0.65 and target<=10:
                sources=[(seat,pos)
                         for seat,hand in enumerate(current)
                         for pos,value in enumerate(hand) if value==target]
                if sources:
                    seat,left=rng.choice(sources)
                else:
                    seat=rng.randrange(len(current))
                    left=rng.randrange(len(current[seat]))
            else:
                seat=rng.randrange(len(current))
                left=rng.randrange(len(current[seat]))
            if len(current[seat])<2:
                continue
            right=rng.randrange(len(current[seat])-1)
            if right>=left:
                right+=1
            if current[seat][left]==current[seat][right]:
                continue
            current[seat][left],current[seat][right]=current[seat][right],current[seat][left]
            new_progress,new_fitness=score(current)
            temperature=4.0*(1.0-step/steps)+0.12
            if (new_fitness>=fitness or
                rng.random()<exp((new_fitness-fitness)/temperature)):
                progress,fitness=new_progress,new_fitness
                if progress>best:
                    best=progress
                    best_orders=tuple(tuple(h) for h in current)
                if progress==10:
                    return best_orders,best
            else:
                current[seat][left],current[seat][right]=current[seat][right],current[seat][left]
    return best_orders,best


def validate_certificate(physical,orders):
    """Independent, exact physical verification; no inferential oracle claim."""
    if len(orders)!=len(physical):
        raise AssertionError("wrong number of seats")
    for hand,schedule in zip(physical,orders):
        if Counter(hand)!=Counter(schedule):
            raise AssertionError("oracle moved a physical card between seats")
    achieved,_=score(orders)
    won,trace=play(physical,RetrospectiveSchedule(orders),
                   Random(0),trace=True,cards_per_turn=1)
    if (independent_replay(physical,trace)>10)!=won:
        raise AssertionError("independent physical oracle replay mismatch")
    if won!=(achieved==10):
        raise AssertionError("oracle score contradicts game.py")
    if any(tuple(seat for seat,_ in moves)!=tuple(
           s for s,hand in enumerate(physical) if len(hand)>round_number)
           for round_number,(_target,moves,_after) in enumerate(trace)):
        raise AssertionError("oracle schedule violates one-card active-seat rule")
    return won,trace


def cohort(players,start,n=N):
    if players not in COUNTS or start not in STARTS[players] or not 1<=n<=N:
        raise ValueError("frozen H279 4/5/6 cohort only")
    tally=Counter()
    certificates=[]
    misses=[]
    for offset in range(n):
        seed=start+offset
        physical=deal(players,Random(seed))
        won,trace=play(physical,champion_standard(players),
                       Random(seed+10000000),trace=True,cards_per_turn=1)
        if (independent_replay(physical,trace)>10)!=won:
            raise AssertionError(("H279 source physical replay error",seed))
        tally["games"]+=1
        tally["champion_wins"]+=int(won)
        if not won:
            tally["champion_losses"]+=1
            orders,achieved=find_certificate(physical,seed)
            feasible,witness=validate_certificate(physical,orders)
            tally["search_certified_feasible"]+=int(feasible)
            if feasible:
                if len(certificates)<3:
                    certificates.append({
                        "seed":seed,
                        "original_hands":[list(h) for h in physical],
                        "winning_own_seat_orders":[list(h) for h in orders],
                        "public_trace":[
                            {"target_before":before,"moves":list(moves),"target_after":after}
                            for before,moves,after in witness]})
            else:
                tally["search_uncertified"]+=1
                tally["uncertified_best_target_progress_total"]+=achieved
                if len(misses)<5:
                    misses.append({"seed":seed,"highest_progress_found":achieved})
        if (offset+1)%20==0:
            print("H279_PROGRESS",players,start,offset+1,dict(tally),flush=True)
    result={"players":players,"start":start,"games":n,
            "frozen_search":{"restarts":RESTARTS,"steps_per_restart":STEPS},
            "counts":dict(sorted(tally.items())),
            "constructive_witnesses":certificates,
            "unproved_failure_examples":misses}
    print("H279_COMPLETE",json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("players",type=int,choices=COUNTS)
    parser.add_argument("start",type=int)
    parser.add_argument("n",type=int,nargs="?",default=N)
    args=parser.parse_args()
    cohort(args.players,args.start,args.n)
