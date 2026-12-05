"""Wild FIVE/SIX STANDARD protocol: public temporal cut instead of owner seats.

Pre-agree a split c = target + offset at the penultimate round.
If a player's private two-card pair straddles [target,c) and [c,10],
send its lower member now and reserve the upper for the final round.
This is a genuinely decentralized one-card strategy; no opponent
cards, oracle, discussion or post-deal signaling is available.

Intentionally a high-risk *hypothesis*. The cut-SAT theorem establishes
only that matching a satisfying cut WOULD win with full information;
it does NOT guarantee that this simple local rule finds such a cut.
Never transfer the omniscient oracle into the playable choice.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from last_copy_shield_standard import paired
from policy_conditioned_posterior import actual_shield,ConditionedFifth
from conditioned_spare_six import ConditionedSpareSix
def opening_length(players):
    # Deliberately defined in the playable module: no dependency on
    # the omniscient diagnostic's residual-hand reconstruction.
    if players not in (5,6):
        raise ValueError('FIVE/SIX STANDARD only')
    return 30//players - 2


@dataclass(frozen=True)
class TemporalCutRelay:
    players:int
    reference:object
    offset:int
    reverse:bool=False

    def __post_init__(self):
        opening_length(self.players)
        if not 1<=self.offset<=6:
            raise ValueError("temporal cut offset must be from 1 to 6")

    def __call__(self,hand,target,history,player,rng):
        old=self.reference(hand,target,history,player,rng)
        if (len(history)!=opening_length(self.players) or len(hand)!=2
                or hand[0]==hand[1] or target>10):
            return old
        shown=Counter(v for _,moves,_ in history for _,v in moves)
        if any(shown[v]==3 for v in range(target,11)):
            return old
        cut=min(11,target+self.offset)
        early=[v for v in hand if target<=v<cut]
        late=[v for v in hand if cut<=v<=10]
        if len(early)==1 and len(late)==1:
            return late[0] if self.reverse else early[0]
        return old


def cohort(players,start,n,audit=15):
    if n<2:raise ValueError("paired runs require at least two games")
    shield=actual_shield(players)
    specialist=(ConditionedFifth(shield) if players==5
                else ConditionedSpareSix(shield,"high"))
    policies={"shield":shield,"specialist":specialist,
              "cut1":TemporalCutRelay(players,shield,1),
              "cut2":TemporalCutRelay(players,shield,2),
              "cut3":TemporalCutRelay(players,shield,3),
              "cut4":TemporalCutRelay(players,shield,4),
              "inverse2":TemporalCutRelay(players,shield,2,True)}
    outcomes={k:bytearray(n) for k in policies}
    changed=Counter()
    witnesses={}
    cutoff=opening_length(players)
    for i in range(n):
        seed=start+i
        initial=deal(players,Random(seed))
        traces={}
        for name,policy in policies.items():
            won,h=play(initial,policy,Random(seed+10_000_000),
                       trace=True,cards_per_turn=1)
            outcomes[name][i]=won
            traces[name]=h
            if i<audit:
                assert (independent_replay(initial,h)>10)==won,(players,seed,name)
                assert all(tuple(p for p,_ in moves)==tuple(range(players))
                           for _,moves,_ in h)
        for name in policies:
            if name=="shield":continue
            assert traces[name][:cutoff]==traces["shield"][:cutoff],(
                "new cut altered frozen opening",players,seed,name)
            if traces[name]!=traces["shield"]:
                changed[name]+=1
            if outcomes[name][i] and not outcomes["shield"][i]:
                witnesses.setdefault((name,"rescue"),seed)
            if outcomes["shield"][i] and not outcomes[name][i]:
                witnesses.setdefault((name,"regression"),seed)
    print("TEMPORAL_CUT_PILOT",players,start,n,
          "wins",{name:sum(a) for name,a in outcomes.items()},
          "changed",dict(changed),"witnesses",witnesses,flush=True)
    for name in policies:
        if name=="shield":continue
        r,l,d,h=paired(outcomes[name],outcomes["shield"])
        print("TEMPORAL_CUT_PAIRED",players,start,n,name,"rescues",r,
              "regressions",l,"delta_pp",round(d,6),
              "half95_pp",round(h,6),flush=True)
    return outcomes


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(5,6))
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=15)
    a=p.parse_args()
    cohort(a.players,a.start,a.count,a.audit)
