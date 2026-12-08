"""H252: real SIX original-deal trial of H251's physically neutral NOISY code.

An exactly reconditioned fourth-round public Bayesian planner is used under
the actual H252 altered opening; never borrow H196's old likelihood.
"""
import argparse
import json
from collections import Counter
from dataclasses import dataclass
from math import comb
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard, pre_h191_standard
from exact_public_team_six import exact_public_team_plan_six
from h251_zero_cost_noisy import noisy_action

STARTS = (1759600000, 1760600000)
GAMES = 200


@dataclass(frozen=True)
class H252Opening:
    def __call__(self, hand, target, history, seat, rng):
        baseline = pre_h191_standard(6)(hand,target,history,seat,rng)
        if len(history) == 1 and target >= 3:
            return noisy_action(hand,target,baseline)
        return baseline


@dataclass(frozen=True)
class H252CoherentSix:
    def __call__(self, hand, target, history, seat, rng):
        if len(history) != 3 or len(hand) != 2:
            return H252Opening()(hand,target,history,seat,rng)
        tables, mass, stats = exact_public_team_plan_six(
            tuple(history),10000,2,"best","h252_noisy_one",
            "initial","portfolio")
        if not tables:
            # No altered-policy plan: use the nonposterior protected shield.
            # The historical H122 control would reconstruct the incompatible
            # H116 original-deal posterior and may exclude real own pairs.
            from standard_champions import pre_h126_six
            return pre_h126_six()(hand,target,history,seat,rng)
        own = tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("H252 real private pair missing from altered-original posterior",
                                  seat,own))
        action = tables[seat][own]
        if action not in hand:
            raise AssertionError("H252 nonphysical card from Bayesian planner")
        return action


def paired_p(rescues, regressions):
    n=rescues+regressions
    if not n: return 1.0
    return min(1.0,2*sum(comb(n,k) for k in range(min(rescues,regressions)+1))/2**n)


def cohort(start, games):
    if start not in STARTS or not 2 <= games <= GAMES:
        raise ValueError("H252 frozen two-block original-deal cohort only")
    controls=(("H196",champion_standard(6)),("H252",H252CoherentSix()))
    wins=Counter()
    stats=Counter()
    first={}
    for i in range(games):
        seed=start+i
        hands=deal(6,Random(seed))
        if tuple(map(len,hands)) != (5,)*6:
            raise AssertionError("not a STANDARD original 30-card SIX deal")
        results={}
        histories={}
        for name,policy in controls:
            won,trace=play(hands,policy,Random(seed+10_000_000),
                           trace=True,cards_per_turn=1)
            results[name]=won
            histories[name]=trace
            wins[name]+=int(won)
            if bool(independent_replay(hands,trace)>10)!=bool(won):
                raise AssertionError("independent original count disagrees")
            for _before,moves,_after in trace:
                if tuple(seat for seat,_ in moves)!=tuple(range(6)):
                    raise AssertionError("attributed simultaneous one-card rule")
        b=histories["H196"]
        t=histories["H252"]
        if b[:1]!=t[:1]:
            raise AssertionError("opening changed before broadcast")
        if len(b)>1 and len(t)>1 and b[1][0]>=3:
            stats["qualified"]+=1
            if (b[1][0],b[1][2])!=(t[1][0],t[1][2]):
                raise AssertionError("H251 obsolete-only substitution altered counting target")
            changes=sum(v!=dict(b[1][1])[seat] for seat,v in t[1][1])
            stats["changed_r1_obsolete_actions"]+=changes
            stats["changed_r1_games"]+=int(changes>0)
            if changes:
                first.setdefault("changed_r1",seed)
        if b!=t:
            stats["changed_full_traces"]+=1
        if results["H252"] and not results["H196"]:
            stats["rescues"]+=1
            first.setdefault("rescue",seed)
        if results["H196"] and not results["H252"]:
            stats["regressions"]+=1
            first.setdefault("regression",seed)
        if (i+1)%25==0:
            print("H252_PROGRESS",start,i+1,flush=True)
    output=dict(start=start,games=games,wins=dict(wins),
                counts=dict(sorted(stats.items())),
                paired_exact_p=paired_p(stats["rescues"],stats["regressions"]),
                first_seeds=first)
    print("H252_COMPLETE "+json.dumps(output,sort_keys=True),flush=True)
    return output


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("start",type=int)
    ap.add_argument("games",type=int)
    a=ap.parse_args()
    cohort(a.start,a.games)
