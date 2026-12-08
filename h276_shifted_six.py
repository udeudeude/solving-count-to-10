"""H276: shifted-adjacent public pair for SIX STANDARD, coherent original-deal belief.

Frozen before seeing any H276 paired original-deck outcomes. Inspired by
H273's post-game public-pair census, NOT trained on H276 development seeds.
Each live seat sees only its own hand and attributable public moves.
A private double-target monopoly certificate is legal because possession
of both outstanding copies excludes a competing target claimant.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random
import argparse
import json

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard, pre_h191_standard, pre_h126_six
from h196_bidirectional_six import H196BidirectionalSix
from h272_two_seat_certified import mutex_action, trigger, prior_trigger
from h273_public_pair_risk_census import public_pairs
from h256_terminal_ten_public_lottery import paired_exact_p
from exact_public_team_six import exact_public_team_plan_six

PLAYERS = 6
CUT = 2
SEEDS = (1971600000, 1972600000)
GAMES = 600
REFERENCE = "h276_shift_adjacent"


def owners(target, history):
    """Pure function of the public transcript; no own or opponent hands."""
    if not trigger(PLAYERS,target,history):
        raise ValueError("H276 owner election outside public trigger")
    return public_pairs(PLAYERS,target,history)["adjacent_shift"]


@dataclass(frozen=True)
class H276Opening:
    def __call__(self,hand,target,history,seat,rng):
        if len(history)>CUT or not 0<=seat<PLAYERS:
            raise ValueError("H276 opening operates only in first three SIX rounds")
        intended=pre_h191_standard(PLAYERS)(hand,target,history,seat,rng)
        if not trigger(PLAYERS,target,history):
            return intended
        return mutex_action(hand,intended,seat,owners(target,history),target)


@dataclass(frozen=True)
class H276CoherentSix:
    def __call__(self,hand,target,history,seat,rng):
        if len(history)<=CUT:
            return H276Opening()(hand,target,history,seat,rng)
        if not prior_trigger(PLAYERS,history):
            return H196BidirectionalSix()(hand,target,history,seat,rng)
        if len(history)==3 and len(hand)==2:
            tables,mass,diagnostic=exact_public_team_plan_six(
                tuple(history),10000,2,"best",REFERENCE,"initial","portfolio")
            if tables:
                own=tuple(sorted(hand))
                if own not in tables[seat]:
                    raise AssertionError(("H276 original-deal posterior excludes true own hand",seat,own))
                return tables[seat][own]
            return pre_h126_six()(hand,target,history,seat,rng)
        if len(hand)==1:
            return hand[0]
        raise AssertionError("H276 unexpected SIX one-card hand length")


def cohort(start,n=GAMES):
    if start not in SEEDS or not 2<=n<=GAMES:
        raise ValueError("only H276 frozen original-deck cohorts allowed")
    counts=Counter()
    witnesses={}
    for k in range(n):
        seed=start+k
        hands=deal(PLAYERS,Random(seed))
        if tuple(map(len,hands)) != (5,)*PLAYERS:
            raise AssertionError("H276 expected original 30 cards, six equal hands")
        base_won,base_trace=play(hands,champion_standard(PLAYERS),
            Random(seed+10000000),trace=True,cards_per_turn=1)
        new_won,new_trace=play(hands,H276CoherentSix(),
            Random(seed+10000000),trace=True,cards_per_turn=1)
        for won,trace in ((base_won,base_trace),(new_won,new_trace)):
            if (independent_replay(hands,trace)>10)!=won:
                raise AssertionError(("H276 independent physical replay mismatch",seed))
            if any(tuple(seat for seat,_ in moves)!=tuple(range(PLAYERS))
                   for _,moves,_ in trace):
                raise AssertionError(("H276 non-attributable or non-one-card move",seed))
        if base_trace[:CUT]!=new_trace[:CUT]:
            raise AssertionError(("H276 changed first two source rounds",seed))
        counts["games"]+=1
        counts["champion_wins"]+=int(base_won)
        counts["challenger_wins"]+=int(new_won)
        counts["rescues"]+=int(new_won and not base_won)
        counts["regressions"]+=int(base_won and not new_won)
        counts["changed_third_round"]+=int(base_trace[:CUT+1]!=new_trace[:CUT+1])
        if new_won and not base_won:
            witnesses.setdefault("rescue",seed)
        if base_won and not new_won:
            witnesses.setdefault("regression",seed)
        if len(base_trace)>CUT:
            t=base_trace[CUT][0]
            public=base_trace[:CUT]
            if trigger(PLAYERS,t,public):
                counts["trigger_games"]+=1
                remaining=[list(x) for x in hands]
                for _,moves,_ in public:
                    for s,v in moves:remaining[s].remove(v)
                pair=owners(t,public)
                copies=[h.count(t) for h in remaining]
                if sum(copies)!=2:
                    raise AssertionError(("H276 incorrect certificate trigger",seed))
                claims=sum(int(copies[s]>0) if s in pair else int(copies[s]==2)
                           for s in range(PLAYERS))
                counts[{0:"local_silent",1:"local_unique",2:"local_collision"}[claims]]+=1
                if not base_won:
                    counts["triggered_champion_defeats"]+=1
        if (k+1)%100==0:
            print("H276_PROGRESS",start,k+1,flush=True)
    result={"players":PLAYERS,"start":start,"games":n,
            "counts":dict(sorted(counts.items())),
            "paired_p":paired_exact_p(counts["rescues"],counts["regressions"]),
            "witnesses":witnesses}
    print("H276_COMPLETE",json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("start",type=int,choices=SEEDS)
    parser.add_argument("n",type=int,nargs="?",default=GAMES)
    args=parser.parse_args()
    cohort(args.start,args.n)
