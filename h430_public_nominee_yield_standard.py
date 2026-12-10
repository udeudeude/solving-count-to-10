"""H430: PUBLIC single-responder nomination against double-target contention.

A live policy can read only its OWN hand, target, attributed public history,
seat and supplied random generator. No oracle or opponents' hands are used.
Separately replayed ORIGINAL paired 30-card experiments FOUR/FIVE/SIX.
"""
import argparse, json
from collections import Counter
from math import comb
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard

CUT={4:5,5:4,6:3}
ROUNDS={4:7,5:6,6:5}
STARTS={4:(20406140000,20406141000),
        5:(20406150000,20406151000),
        6:(20406160000,20406161000)}
GAMES=300

def nominated_seat(players,target,history):
    """Public-only, predetermined role for yielding an overloaded target."""
    if players not in CUT:raise ValueError("4/5/6 only")
    signature=target*11+len(history)*17
    for j,(_before,moves,_after) in enumerate(history):
        for seat,card in moves:
            signature+=(j+1)*(seat+3)*(card+7)
    return signature%players

class H430Yield:
    """One public nominee MAY privately yield a threatened target card."""
    def __init__(self,players,reference=None):
        if players not in CUT:raise ValueError(players)
        self.players=players
        self.reference=champion_standard(players) if reference is None else reference
        self.own_deviation=set()

    def __call__(self,hand,target,history,seat,rng):
        n=self.players
        # The last row for FIVE/SIX is forced by each seat's single card.
        if n in (5,6) and len(hand)==1 and len(history)==ROUNDS[n]-1:
            return hand[0]
        # A changed FOUR sixth row invalidates H384's original likelihood.
        # Own deviations are remembered PRIVATELY by this seat alone.
        if n==4 and len(history)==6 and seat in self.own_deviation:
            return min(hand)
        try:
            old=self.reference(hand,target,history,seat,rng)
        except (AssertionError, ValueError):
            if n==4 and len(history)==6:
                return min(hand)  # legal fixed fallback, NOT calibrated posterior
            raise
        if not (len(history)==CUT[n] and 9<=target<=10 and old==target):
            return old
        spent=Counter(card for _t,moves,_a in history for _s,card in moves)
        if spent[target]!=1 or hand.count(target)!=1:
            return old
        if seat!=nominated_seat(n,target,history):
            return old
        obsolete=sorted(v for v in hand if v<target)
        if not obsolete:
            return old
        self.own_deviation.add(seat)
        return obsolete[0]

def paired(challenger,control):
    rescues=sum(a and not b for a,b in zip(challenger,control))
    regress=sum(b and not a for a,b in zip(challenger,control))
    m=rescues+regress
    n=len(control)
    p=1 if not m else min(1,2*sum(comb(m,k) for k in range(min(rescues,regress)+1))/2**m)
    d=(rescues-regress)/n
    half=(196*max(0,((rescues+regress)/n-d*d)/(n-1))**.5) if n>1 else 0
    return dict(rescues=rescues,regressions=regress,exact_two_sided_p=p,
                delta_percentage_points=100*d,approx_half95_percentage_points=half)

def cohort(players,start,games=GAMES):
    if players not in STARTS or start not in STARTS[players] or not 2<=games<=GAMES:
        raise ValueError("only preregistered original cohorts")
    flags={k:bytearray(games) for k in ("champion","public_nominee","changed")}
    witnesses={}
    for i in range(games):
        seed=start+i
        original=deal(players,Random(seed))
        assert Counter(v for h in original for v in h)==Counter({r:3 for r in range(1,11)})
        assert tuple(map(len,original))==((8,8,7,7) if players==4 else (30//players,)*players)
        old,ho=play(original,champion_standard(players),Random(seed+10000000),trace=True,cards_per_turn=1)
        candidate,hc=play(original,H430Yield(players),Random(seed+10000000),trace=True,cards_per_turn=1)
        assert (independent_replay(original,ho)>10)==old
        assert (independent_replay(original,hc)>10)==candidate
        assert len(ho)<=ROUNDS[players] and len(hc)<=ROUNDS[players]
        assert old or len(ho)==ROUNDS[players]
        assert candidate or len(hc)==ROUNDS[players]
        assert all(tuple(s for s,_ in actions)==tuple(range(players))
                   for trace in (ho,hc) for _before,actions,_after in trace)
        assert ho[:CUT[players]]==hc[:CUT[players]]
        changed=ho!=hc
        flags["champion"][i]=int(old)
        flags["public_nominee"][i]=int(candidate)
        flags["changed"][i]=int(changed)
        if changed:
            witnesses.setdefault("first_changed",seed)
        if candidate and not old:
            witnesses.setdefault("first_rescue",seed)
        if old and not candidate:
            witnesses.setdefault("first_regression",seed)
        if (i+1)%50==0:print("H430_PROGRESS",players,start,i+1,flush=True)
    stats=paired(flags["public_nominee"],flags["champion"])
    out=dict(experiment="H430",players=players,start=start,games=games,
             counts=dict(champion_wins=sum(flags["champion"]),
                         public_nominee_wins=sum(flags["public_nominee"]),
                         changed_public_deals=sum(flags["changed"])),
             paired=stats,
             flags_hex={k:bytes(v).hex() for k,v in flags.items()},
             all_original_physical_games_independently_replayed=True,
             witnesses=witnesses,
             disclaimer="Legal public nominee and own-hand-only veto; development only, no championship holdouts.")
    print("H430_COMPLETE "+json.dumps(out,sort_keys=True),flush=True)
    return out

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--players",type=int,choices=(4,5,6),required=True)
    p.add_argument("--start",type=int,required=True)
    p.add_argument("--games",type=int,default=GAMES)
    a=p.parse_args()
    cohort(a.players,a.start,a.games)
