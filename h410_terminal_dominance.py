"""H410: full-support physical dominance, FOUR/FIVE/SIX original one-card rules.
Live policies receive ONLY own cards and public attributable history.
FOUR ends after round 7 (two cards unused); FIVE/SIX have a compulsory final row.
"""
import argparse, json
from collections import Counter
from dataclasses import dataclass, field
from itertools import product
from random import Random
from anonymous_terminal_standard import CUT, advance, available_outcomes
from game import deal, play
from final_round_reservation import independent_replay
from h396_five_early_window import paired
from standard_champions import champion_standard

STARTS={4:(20405300000,20405310000),5:(20405400000,20405410000),
        6:(20405500000,20405510000)}
GAMES=300

def residual(players,target,history):
    if players not in STARTS or len(history)!=CUT[players]: raise ValueError("cut")
    tally=Counter()
    expected=1
    for before,moves,after in history:
        if before!=expected or tuple(s for s,_ in moves)!=tuple(range(players)):
            raise ValueError("public attributable trace")
        counts=Counter(v for _,v in moves)
        if any(v not in range(1,11) for v in counts): raise ValueError("rank")
        expected=advance(expected,tuple(counts[v] for v in range(1,11)))
        if expected!=after: raise ValueError("count")
        tally.update(counts)
    if expected!=target or not 1<=target<=10: raise ValueError("target")
    left=tuple(3-tally[v] for v in range(1,11))
    if min(left)<0 or sum(left)!={4:6,5:10,6:12}[players]:
        raise ValueError("physical deck")
    return left

def outcome(players,target,left,opponents,own):
    row=tuple(opponents[i]+int(i+1==own) for i in range(10))
    if any(row[i]>left[i] for i in range(10)): raise ValueError("overdraw")
    nxt=advance(target,row)
    if nxt>10 or players==4: return nxt>10
    final=tuple(left[i]-row[i] for i in range(10))
    assert min(final)>=0 and sum(final)==players
    return advance(nxt,final)>10

def certificate(players,hand,target,history,old):
    hand=tuple(sorted(hand))
    if len(hand)!=2 or hand[0]==hand[1] or old not in hand:
        raise ValueError("distinct own terminal pair")
    left=residual(players,target,history)
    held=Counter(hand)
    external=tuple(left[i]-held[i+1] for i in range(10))
    if min(external)<0: raise ValueError("hand not physical")
    other=hand[1] if old==hand[0] else hand[0]
    a=b=helps=hurts=worlds=0
    for sample,weight in available_outcomes(external,players-1):
        original=outcome(players,target,left,sample,old)
        alternative=outcome(players,target,left,sample,other)
        a+=weight*int(original); b+=weight*int(alternative)
        helps+=weight*int(alternative and not original)
        hurts+=weight*int(original and not alternative)
        worlds+=1
    assert worlds>0
    return dict(other=other,dominates=(hurts==0 and helps>0),
                zero=(a==0 and b>0),helps=helps,hurts=hurts,
                original_winning_samples=a,alternative_winning_samples=b,
                anonymous_multisets=worlds)

@dataclass
class H410Fence:
    players:int
    mode:str="dominance"
    reference:object=field(default=None,repr=False)
    def __post_init__(self):
        if self.players not in STARTS or self.mode not in ("zero","dominance"):
            raise ValueError("FOUR/FIVE/SIX and zero/dominance only")
        if self.reference is None: self.reference=champion_standard(self.players)
    def __call__(self,hand,target,history,seat,rng):
        old=self.reference(hand,target,history,seat,rng)
        assert old in hand
        if len(history)!=CUT[self.players] or len(set(hand))!=2: return old
        c=certificate(self.players,hand,target,history,old)
        if c["zero" if self.mode=="zero" else "dominates"]:
            return c["other"]
        return old

def actual_harm(physical,prefix,actor,old,new):
    """Independent OFFLINE physical-hands skeptical check, never a live policy."""
    hands=[list(h) for h in physical]
    for _before,moves,_after in prefix:
        for s,v in moves: hands[s].remove(v)
    assert old in hands[actor] and new in hands[actor]
    left=Counter(x for h in hands for x in h)
    whole=tuple(left[v] for v in range(1,11))
    others=[s for s in range(len(hands)) if s!=actor]
    for chosen in product(*(sorted(set(hands[s])) for s in others)):
        cc=Counter(chosen); sample=tuple(cc[v] for v in range(1,11))
        if (outcome(len(hands),prefix[-1][2],whole,sample,old) and
            not outcome(len(hands),prefix[-1][2],whole,sample,new)):
            return True
    return False

def cohort(players,start,games=GAMES,audit=GAMES):
    if (players not in STARTS or start not in STARTS[players] or
        not 2<=games<=GAMES or not 0<=audit<=games):
        raise ValueError("unfrozen player/deal block")
    flags={k:bytearray(games) for k in ("champion","zero","dominance")}
    stats=Counter();witnesses={}
    for i in range(games):
        seed=start+i
        physical=deal(players,Random(seed))
        assert tuple(map(len,physical))=={4:(8,8,7,7),5:(6,)*5,6:(5,)*6}[players]
        assert Counter(v for h in physical for v in h)==Counter({v:3 for v in range(1,11)})
        arms={"champion":champion_standard(players),
              "zero":H410Fence(players,"zero"),"dominance":H410Fence(players)}
        traces={}
        for name,policy in arms.items():
            won,trace=play(physical,policy,Random(seed+10000000),
                           trace=True,cards_per_turn=1)
            flags[name][i]=int(won);traces[name]=trace
            assert len(trace)<={4:7,5:6,6:5}[players]
            assert won or len(trace)=={4:7,5:6,6:5}[players]
            assert all(tuple(s for s,_ in moves)==tuple(range(players))
                       for _t,moves,_a in trace)
            if i<audit: assert (independent_replay(physical,trace)>10)==won
        old=traces["champion"]
        for name in ("zero","dominance"):
            new=traces[name]
            assert old[:CUT[players]]==new[:CUT[players]]
            assert not(flags["champion"][i] and not flags[name][i]),(
                "nonregression theorem falsified",players,seed,name)
            if flags[name][i] and not flags["champion"][i]:
                witnesses.setdefault(name+"_rescue",seed)
            if old!=new:
                stats[name+"_changed_games"]+=1
                witnesses.setdefault(name+"_first_change",seed)
                m_old=dict(old[CUT[players]][1]);m_new=dict(new[CUT[players]][1])
                remaining=[list(h) for h in physical]
                for _t,moves,_a in old[:CUT[players]]:
                    for s,v in moves:remaining[s].remove(v)
                for s,old_rank in m_old.items():
                    if m_new[s]==old_rank:continue
                    cert=certificate(players,remaining[s],old[CUT[players]][0],
                                     old[:CUT[players]],old_rank)
                    assert cert["other"]==m_new[s] and cert["dominates"]
                    assert name!="zero" or cert["zero"]
                    assert not actual_harm(physical,old[:CUT[players]],
                                           s,old_rank,m_new[s]),(
                        "actual opponent hands refute certificate",seed,s)
                    stats[name+"_changed_seat_actions"]+=1
                    if name=="dominance" and not cert["zero"]:
                        stats["dominance_only_actions"]+=1
        if (i+1)%50==0:
            print("H410_PROGRESS",players,start,i+1,flush=True)
    result=dict(experiment="H410",players=players,start=start,games=games,
       independently_replayed_all=(audit==games),
       wins={k:sum(v) for k,v in flags.items()},
       flags_hex={k:bytes(v).hex() for k,v in flags.items()},
       paired={k:paired(flags[k],flags["champion"]) for k in ("zero","dominance")},
       dominance_vs_zero=paired(flags["dominance"],flags["zero"]),
       stats=dict(stats),witnesses=witnesses,
       caveat="Exploratory original-deck development only; untouched holdouts reserved.")
    print("H410_COMPLETE "+json.dumps(result,sort_keys=True),flush=True)
    return result

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--players",type=int,choices=(4,5,6),required=True)
    parser.add_argument("--start",type=int,required=True)
    parser.add_argument("--games",type=int,default=GAMES)
    parser.add_argument("--audit",type=int,default=GAMES)
    args=parser.parse_args()
    cohort(args.players,args.start,args.games,args.audit)
