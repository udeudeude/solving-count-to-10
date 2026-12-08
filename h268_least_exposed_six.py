"""H268: public LEAST-FUTURE-EXPOSED third-last mutex for SIX STANDARD.

This is deliberately DIFFERENT from H267's +1 rotating nominee.
One predeclared seat claims the current target, based only on attributable
earlier plays above that target. Every other seat defers a target play if
its own three-card hand offers an alternative. Full original-deck Bayesian
planning is recomputed under THIS altered opening, not H196/H267 likelihoods.
A player's decision sees only own hand and the public prior transcript.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random
import argparse
import json

from game import deal, play
from final_round_reservation import independent_replay
from h266_public_nominator_census import public_nominees
from h267_rotate_next_mutex import trigger, prior_trigger, mutex_action
from h196_bidirectional_six import H196BidirectionalSix
from exact_public_team_six import exact_public_team_plan_six
from h256_terminal_ten_public_lottery import paired_exact_p
from standard_champions import champion_standard, pre_h191_standard, pre_h126_six

PLAYERS = 6
CUT = 2
GAMES = 400
SEEDS = (1881600000, 1882600000)
REFERENCE = "h268_least_exposed"


def public_owner(target, history):
    """No private-card information, even for tie-breaking."""
    return public_nominees(PLAYERS, target, history)["least_future_exposed"]


@dataclass(frozen=True)
class H268Opening:
    def __call__(self, hand, target, history, seat, rng):
        if len(history) > CUT or not 0 <= seat < PLAYERS:
            raise ValueError("H268 opening only in first three SIX rounds")
        source = pre_h191_standard(PLAYERS)(hand,target,history,seat,rng)
        if not trigger(PLAYERS,target,history):
            return source
        return mutex_action(hand,source,seat,public_owner(target,history),target)


@dataclass(frozen=True)
class H268Coherent:
    def __call__(self,hand,target,history,seat,rng):
        if len(history) <= CUT:
            return H268Opening()(hand,target,history,seat,rng)
        if not prior_trigger(PLAYERS,history):
            return H196BidirectionalSix()(hand,target,history,seat,rng)
        if len(history)==3 and len(hand)==2:
            tables,mass,diag=exact_public_team_plan_six(
                tuple(history),10000,2,"best",REFERENCE,"initial","portfolio")
            if tables:
                own=tuple(sorted(hand))
                if own not in tables[seat]:
                    raise AssertionError(("H268 own physical pair excluded",seat,own))
                return tables[seat][own]
            return pre_h126_six()(hand,target,history,seat,rng)
        if len(hand)==1:
            return hand[0]
        return H268Opening()(hand,target,history,seat,rng)


def cohort(start,n=GAMES):
    if start not in SEEDS or not 2 <= n <= GAMES:
        raise ValueError("only frozen H268 development seeds and sizes")
    counts=Counter()
    witnesses={}
    for k in range(n):
        seed=start+k
        physical=deal(PLAYERS,Random(seed))
        if tuple(map(len,physical))!=(5,)*PLAYERS:
            raise AssertionError("original six-player hand geometry violated")
        incumbent,control=play(physical,champion_standard(PLAYERS),
            Random(seed+10000000),trace=True,cards_per_turn=1)
        challenger,trace=play(physical,H268Coherent(),
            Random(seed+10000000),trace=True,cards_per_turn=1)
        for won,public in ((incumbent,control),(challenger,trace)):
            if (independent_replay(physical,public)>10)!=won:
                raise AssertionError(("independent physical replay",seed))
            if any(tuple(s for s,v in moves)!=tuple(range(PLAYERS))
                   for before,moves,after in public):
                raise AssertionError("missing/extra/anonymous attributable play")
        if control[:CUT]!=trace[:CUT]:
            raise AssertionError(("changed prior two rounds",seed))
        counts["games"]+=1
        counts["champion_wins"]+=int(incumbent)
        counts["challenger_wins"]+=int(challenger)
        counts["rescues"]+=int(challenger and not incumbent)
        counts["regressions"]+=int(incumbent and not challenger)
        counts["changed_third_last_round"]+=int(
            control[:CUT+1]!=trace[:CUT+1])
        if challenger and not incumbent:
            witnesses.setdefault("rescue",seed)
        if incumbent and not challenger:
            witnesses.setdefault("regression",seed)
        if len(control)>CUT and trigger(PLAYERS,control[CUT][0],control[:CUT]):
            counts["triggers"]+=1
            target=control[CUT][0]
            rem=[list(h) for h in physical]
            for before,moves,after in control[:CUT]:
                for seat,value in moves:rem[seat].remove(value)
            owner=public_owner(target,control[:CUT])
            counts["owner_has_target"]+=int(target in rem[owner])
            counts["triggered_champion_defeats"]+=int(not incumbent)
        if (k+1)%100==0:
            print("H268_PROGRESS",start,k+1,flush=True)
    payload={"players":PLAYERS,"start":start,"games":n,
        "counts":dict(sorted(counts.items())),
        "paired_p":paired_exact_p(counts["rescues"],counts["regressions"]),
        "witnesses":witnesses}
    print("H268_COMPLETE",json.dumps(payload,sort_keys=True),flush=True)
    return payload


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("n",nargs="?",type=int,default=GAMES)
    args=p.parse_args()
    cohort(args.start,args.n)
