"""H260: preempt a short-seat ten at FOUR's third-last round, then
RECOMPUTE the original 30-card exact terminal posterior under that altered
opening. All live decisions use own cards and public attributed actions only.

Predeclared strategy, NEVER informed by the other hands seen in offline H259.
"""
import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations_with_replacement
from random import Random
import json

from game import deal, play
from final_round_reservation import independent_replay
from h128_four_true_prior import compatible, subtract, weight_of_world, winner
from h219_last_copy_guard import LastCopyGuard
from h256_terminal_ten_public_lottery import paired_exact_p

MODE = "obsolete_only"
SHORT_SENDER = 3
EARLY_ROUND = 5
LATE_ROUND = 6
SEEDS = (1791400000, 1792400000)
GAMES = 900


@dataclass(frozen=True)
class H260Opening:
    def __call__(self, hand, target, history, seat, rng):
        intended = LastCopyGuard(4, MODE)(hand, target, history, seat, rng)
        if (len(history) == EARLY_ROUND and seat == SHORT_SENDER
            and len(hand) == 2 and hand.count(10) == 1
            and target >= 8 and target <= 10
            and intended != 10 and intended < target
            and sum(v == 10 for _, actions, _ in history
                    for _, v in actions) == 1):
            return 10
        return intended


@lru_cache(maxsize=256)
def h260_plan(public):
    """Exact initial-deal-weighted SIX-round PUBLIC Bayesian terminal table.

    Critical difference from H220: a hypothetical world is consistent iff
    H260Opening, rather than H220's unchanged H219 opening, would have
    generated EVERY attributed card in that PUBLIC history.
    """
    public = tuple(public)
    if len(public) != 6 or any(tuple(p for p, _ in actions) != (0,1,2,3)
                               for _, actions, _ in public):
        raise ValueError("FOUR original six-round public prefix required")
    shown = Counter(v for _,actions,_ in public for _,v in actions)
    remaining = tuple(3-shown[v] for v in range(1,11))
    if sum(remaining) != 6 or min(remaining) < 0:
        raise ValueError("invalid original 30-card public prefix")
    reference = H260Opening()
    pairs = tuple(h for h in combinations_with_replacement(range(1,11),2)
                  if subtract(remaining,h) is not None)
    singles = tuple((v,) for v in range(1,11) if remaining[v-1])
    allowed = tuple(tuple(h for h in (pairs if seat<2 else singles)
                          if compatible(public,seat,h,reference))
                    for seat in range(4))
    if any(not x for x in allowed):
        raise AssertionError("H260 zero initial-private posterior support")
    worlds = []
    for h0 in allowed[0]:
        l0 = subtract(remaining,h0)
        for h1 in allowed[1]:
            l1 = subtract(l0,h1)
            if l1 is None: continue
            for h2 in allowed[2]:
                l2 = subtract(l1,h2)
                if l2 is None: continue
                for h3 in allowed[3]:
                    l3 = subtract(l2,h3)
                    if l3 is None or any(l3): continue
                    hands = (h0,h1,h2,h3)
                    weight = weight_of_world(public,hands,remaining,"initial")
                    payoff = tuple(winner(public[-1][2],*hands,a,b)
                                   for a in h0 for b in h1)
                    if weight <= 0 or len(payoff) != 4:
                        raise AssertionError("H260 invalid physical likelihood")
                    worlds.append((h0,h1,weight,payoff))
    if not worlds:
        raise AssertionError("H260 physical posterior has no joint worlds")
    types = {s: sorted({w[s] for w in worlds}) for s in (0,1)}
    byhand={s: defaultdict(list) for s in (0,1)}
    for w in worlds:
        byhand[0][w[0]].append(w)
        byhand[1][w[1]].append(w)
    def start(label):
        preferred={"low":(0,0),"high":(1,1),
                   "low_high":(0,1),"high_low":(1,0)}[label]
        return {s:{h:preferred[s] for h in types[s]} for s in (0,1)}
    def score(a):
        return sum(weight*payoff[2*a[0][h0]+a[1][h1]]
                   for h0,h1,weight,payoff in worlds)
    def improve(a,order):
        for _ in range(4):
            changes=0
            for s in order:
                for h in types[s]:
                    if h[0]==h[1]: continue
                    sums=[0,0]
                    for h0,h1,weight,payoff in byhand[s][h]:
                        other=a[1-s][h1 if s==0 else h0]
                        for choice in (0,1):
                            ix = 2*choice+other if s==0 else 2*other+choice
                            sums[choice] += weight*payoff[ix]
                    current=a[s][h]
                    if sums[0]!=sums[1]:
                        chosen=int(sums[1]>sums[0])
                        changes+=int(current!=chosen)
                        a[s][h]=chosen
            if not changes: break
        return a
    best_actions = start("low")
    best=score(best_actions)
    for label in ("low","high","low_high","high_low"):
        for order in ((0,1),(1,0)):
            trial=improve(start(label),order)
            objective=score(trial)
            if objective>best:
                best, best_actions=objective,trial
    mass=sum(w[2] for w in worlds)
    if not 0 <= best <= mass:
        raise AssertionError("invalid H260 expected payoff")
    return ({s:{h:h[best_actions[s][h]] for h in types[s]} for s in (0,1)},
            (len(worlds),mass,best))


@dataclass(frozen=True)
class H260CoherentFour:
    def __call__(self, hand, target, history, seat, rng):
        if len(hand)==1:
            return hand[0]
        if len(history) < LATE_ROUND:
            return H260Opening()(hand,target,history,seat,rng)
        if len(history) == LATE_ROUND and seat in (0,1) and len(hand)==2:
            tables,info=h260_plan(tuple(history))
            own=tuple(sorted(hand))
            if own not in tables[seat]:
                raise AssertionError(("own H260 pair excluded by original physical posterior",seat,own))
            selected=tables[seat][own]
            if selected not in hand:
                raise AssertionError("H260 missing card")
            return selected
        return H260Opening()(hand,target,history,seat,rng)


def cohort(start,games=GAMES):
    if start not in SEEDS or not 2<=games<=GAMES:
        raise ValueError("unregistered FOUR one-card test cohort")
    from standard_champions import champion_standard
    counts=Counter()
    witness={}
    for j in range(games):
        seed=start+j
        hands=deal(4,Random(seed))
        if tuple(map(len,hands))!=(8,8,7,7):
            raise AssertionError("FOUR unequal original deal")
        c,old=play(hands,champion_standard(4),Random(seed+10_000_000),
                   cards_per_turn=1,trace=True)
        p,new=play(hands,H260CoherentFour(),Random(seed+10_000_000),
                   cards_per_turn=1,trace=True)
        if (independent_replay(hands,old)>10)!=c or (independent_replay(hands,new)>10)!=p:
            raise AssertionError("independent original game replay mismatch")
        if old[:EARLY_ROUND]!=new[:EARLY_ROUND]:
            raise AssertionError("altered an unregistered early round")
        counts["games"]+=1
        counts["champion_wins"]+=int(c)
        counts["challenger_wins"]+=int(p)
        counts["opening_changed"]+=int(old[:LATE_ROUND]!=new[:LATE_ROUND])
        counts["whole_trace_changed"]+=int(old!=new)
        counts["rescues"]+=int(p and not c)
        counts["regressions"]+=int(c and not p)
        if p and not c: witness.setdefault("rescue",seed)
        if c and not p: witness.setdefault("regression",seed)
        if old[:LATE_ROUND]!=new[:LATE_ROUND]:
            witness.setdefault("opening_change",seed)
        if (j+1)%100==0:
            print("H260_PROGRESS",start,j+1,flush=True)
    result={"start":start,"players":4,"games":games,
            "counts":dict(sorted(counts.items())),
            "paired_two_sided_p":paired_exact_p(counts["rescues"],counts["regressions"]),
            "witnesses":witness}
    print("H260_COMPLETE",json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int)
    p.add_argument("games",type=int,nargs="?",default=GAMES)
    x=p.parse_args()
    cohort(x.start,x.games)
