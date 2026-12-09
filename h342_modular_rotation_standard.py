"""H342: beat-frequency resonance in rotating public target ownership.

Original STANDARD 4/5/6 no-talk full games. All H342 policies observe only
their own cards, the public attributable previous plays, target and seat.
The independent mathematical premise: when the target advances exactly one
rank on each consecutive round, owner = (target-1+step*round) mod n has
period n / gcd(n,step+1). Ordinary step=1 thus locks HALF the seats out of
a 4- or 6-player perfect +1 progression. Step 2 (FOUR) / 4 (SIX)
restores full owner rotation. Test whether this arithmetic matters to wins.
"""
import argparse
import json
from collections import Counter
from dataclasses import dataclass
from math import comb, gcd
from random import Random

from final_round_reservation import independent_replay
from game import deal, play
from standard_champions import champion_standard

STARTS={
    4:(12441000000,12442000000),
    5:(12451000000,12452000000),
    6:(12461000000,12462000000),
}
N=600
CORRECTED={4:2,5:1,6:4}
MODES=("step1","coprime","lock")


def owner_period(players,step):
    return players//gcd(players,step+1)


@dataclass(frozen=True)
class H342RotatingCertificate:
    players:int
    mode:str

    def __post_init__(self):
        if self.players not in STARTS or self.mode not in MODES:
            raise ValueError("FOUR/FIVE/SIX H342 frozen modes only")

    def step(self):
        return {"step1":1,"coprime":CORRECTED[self.players],
                "lock":-1}[self.mode]

    def __call__(self,hand,target,history,seat,rng):
        if not hand or not 0<=seat<self.players:
            raise ValueError("own physical hand and legal seat required")
        round_index=len(history)
        choices=tuple(sorted(set(hand)))
        spent=sum(v==target for _before,moves,_after in history
                  for _p,v in moves)
        if target in hand:
            if spent==2:
                return target  # exactly one survivor is physically possible
            if spent==0:
                nominated=(target-1+self.step()*round_index)%self.players
                if seat==nominated or hand.count(target)==3:
                    return target  # unique public claimant or private monopoly
        # Save the target if some other seat is nominated. Avoid spending future
        # singleton ranks as fillers where an obsolete card exists.
        options=[v for v in choices if v!=target]
        if not options:
            return choices[0]  # forced final singleton: collisions may happen
        multiplicity=Counter(hand)
        old=[v for v in options if v<target]
        if old:
            return min(old,key=lambda v:(-multiplicity[v],-v))
        owned=[v for v in options if v>=target and
               (v-1+self.step()*round_index)%self.players==seat]
        if owned:
            return min(owned,key=lambda v:(-multiplicity[v],-v))
        return min(options,key=lambda v:(-multiplicity[v],-v))


def exact_p(a,b):
    n=a+b
    if not n:
        return 1.
    term=2.**(-n)
    total=term
    for k in range(1,min(a,b)+1):
        term*= (n-k+1)/k
        total+=term
    return min(1.,2*total)


def first_fatal_round(history):
    """Return first mathematically irreversible public doom, if any.

    Death = a needed rank has all three physical copies already spent;
    capacity = more distinct future ranks than the remaining total plays.
    Counts and move attribution are from PUBLIC history alone.
    """
    if not history:
        return None
    players=len(history[0][1])
    horizon={4:7,5:6,6:5}[players]
    shown=Counter()
    for index,(_before,moves,after) in enumerate(history):
        shown.update(v for _seat,v in moves)
        if after>10:
            return None
        gone=tuple(v for v in range(after,11) if shown[v]==3)
        remaining_slots=players*(horizon-index-1)
        insufficient=(11-after)>remaining_slots
        if gone or insufficient:
            return {"round":index+1,"rank":gone[0] if gone else None,
                    "cause":"both" if gone and insufficient else
                            "missing_rank" if gone else "insufficient_turns"}
    return None


def cohort(players,start,n=N):
    if players not in STARTS or start not in STARTS[players] or not 2<=n<=N:
        raise ValueError("only registered original 4/5/6 development samples")
    policies={"champion":champion_standard(players)}
    policies.update({m:H342RotatingCertificate(players,m) for m in MODES})
    stats=Counter()
    first_witness={}
    winners={name:bytearray(n) for name in policies}
    for j in range(n):
        seed=start+j
        physical=deal(players,Random(seed))
        assert tuple(map(len,physical))==(
            (8,8,7,7) if players==4 else (30//players,)*players)
        for name,policy in policies.items():
            win,history=play(physical,policy,Random(seed+10000000),
                             trace=True,cards_per_turn=1)
            assert (independent_replay(physical,history)>10)==win
            assert len(history)<={4:7,5:6,6:5}[players]
            assert all(tuple(s for s,_v in moves)==tuple(range(players))
                       for _before,moves,_after in history)
            if not win:
                assert len(history)=={4:7,5:6,6:5}[players]
            winners[name][j]=int(win)
            stats[name+"_wins"]+=int(win)
            fatal=first_fatal_round(history)
            if fatal:
                assert not win
                stats[name+"_fatal_"+fatal["cause"]]+=1
                stats[name+"_first_fatal_round_"+str(fatal["round"])]+=1
                if fatal["rank"] is not None:
                    stats[name+"_first_dead_rank_"+str(fatal["rank"])]+=1
                first_witness.setdefault(name+"_fatal_"+fatal["cause"],seed)
            elif not win:
                raise AssertionError("a lost complete game must have no turns left")
            else:
                stats[name+"_victory_before_limit"]+=int(
                    len(history)<{4:7,5:6,6:5}[players])
            if name!="champion":
                # Earliest two rounds have non-target alternatives in EVERY
                # seat and therefore the optional three-copy election is
                # collision-free (unspent phase); sole-survivor is also safe.
                for _r,(before,moves,after) in enumerate(history[:2]):
                    used=Counter(v for _a,acts,_b in history[:_r]
                                 for _s,v in acts)
                    if used[before] in (0,2):
                        assert sum(v==before for _seat,v in moves)<=1
        for name in MODES:
            a=winners[name][j];b=winners["champion"][j]
            stats[name+"_rescue"]+=int(a and not b)
            stats[name+"_regression"]+=int(b and not a)
            if a and not b:first_witness.setdefault(name+"_rescue",seed)
            if b and not a:first_witness.setdefault(name+"_regression",seed)
        stats["physical_games"]+=1
        if (j+1)%100==0:
            print("H342_PROGRESS",players,start,j+1,
                  {x:stats[x+"_wins"] for x in policies},flush=True)
    result={
        "players":players,"start":start,"games":n,
        "champion_version":"authentic seven-round FOUR H262" if players==4 else
                            "qualified FIVE H216" if players==5 else
                            "qualified SIX H196",
        "periods":{m:owner_period(players,policies[m].step())
                   for m in MODES},
        "counts":dict(sorted(stats.items())),
        "paired_p_vs_champion":{
            m:exact_p(stats[m+"_rescue"],stats[m+"_regression"])
            for m in MODES},
        "failure_witnesses":first_witness,
        "independent_original_physical_replay":True,
        "no_real_opponent_hidden_card_policy_input":True,
    }
    print("H342_COMPLETE",json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=STARTS)
    p.add_argument("start",type=int)
    p.add_argument("games",nargs="?",type=int,default=N)
    a=p.parse_args()
    cohort(a.players,a.start,a.games)
