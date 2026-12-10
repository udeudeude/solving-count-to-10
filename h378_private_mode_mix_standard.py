"""H378 pre-registered actual legal private/public-only terminal mode mixtures."""
import argparse
from collections import Counter
from dataclasses import dataclass
import json
from random import Random
from game import deal,play
from h373_private_safe_filler_standard import CUT,ROUNDS,SIZES
from h376_public_attribution_terminal import H376Strategy,terminal_choice_h376
from h196_bidirectional_six import exact_paired_p
from final_round_reservation import independent_replay
from standard_champions import champion_standard

MODES=("cyclic","avoid_seen","even_avoid","odd_avoid","target_present_avoid",
       "target_absent_avoid","spent_target_avoid","stalled_avoid",
       "duplicate_future_favor")
BASES={4:20376600000,5:20376620000,6:20376640000}

def local_chart(players,mode,hand,target,history,seat):
    if players not in BASES or mode not in MODES or not hand:
        raise ValueError("registered count, mode, own hand")
    if mode in ("cyclic","avoid_seen"):
        return mode
    if mode in ("even_avoid","odd_avoid"):
        parity=0 if mode=="even_avoid" else 1
        return "avoid_seen" if seat%2==parity else "cyclic"
    if mode=="target_present_avoid":
        return "avoid_seen" if target in hand else "cyclic"
    if mode=="target_absent_avoid":
        return "avoid_seen" if target not in hand else "cyclic"
    if mode=="spent_target_avoid":
        seen=sum(v==target for _before,moves,_after in history for _seat,v in moves)
        return "avoid_seen" if seen else "cyclic"
    if mode=="stalled_avoid":
        return "avoid_seen" if history and history[-1][0]==history[-1][2] else "cyclic"
    assert mode=="duplicate_future_favor"
    freq=Counter(v for v in hand if v>target)
    return "favor_seen" if max(freq.values(),default=0)>=2 else "avoid_seen"

@dataclass(frozen=True)
class H378Strategy:
    players:int
    mode:str
    def __post_init__(self):
        if self.players not in BASES or self.mode not in MODES:
            raise ValueError("4/5/6 STANDARD only, registered mode")
    def __call__(self,hand,target,history,seat,rng):
        if len(history)<CUT[self.players]:
            return H376Strategy(self.players,"cyclic")(hand,target,history,seat,rng)
        chosen=local_chart(self.players,self.mode,hand,target,history,seat)
        return terminal_choice_h376(self.players,hand,target,history,seat,chosen)

def paired(a,b):
    assert a and len(a)==len(b)
    r=sum(int(x and not y) for x,y in zip(a,b))
    l=sum(int(y and not x) for x,y in zip(a,b))
    return dict(rescues=r,regressions=l,delta_pp=100*(r-l)/len(a),
                exact_p_two_sided=exact_paired_p(r,l))

def cohort(players,offset,n=300,audit=300):
    if players not in BASES or offset not in (0,10000) or not 1<=n<=300 or not 0<=audit<=n:
        raise ValueError("registered 300 game physical cohort and audit bounds")
    arms={m:H378Strategy(players,m) for m in MODES}
    champion=champion_standard(players)
    wins={m:bytearray(n) for m in MODES}
    cwins=bytearray(n)
    different=Counter()
    examples={}
    for i in range(n):
        seed=BASES[players]+offset+i
        physical=deal(players,Random(seed))
        assert tuple(map(len,physical))==SIZES[players]
        assert Counter(v for h in physical for v in h)==Counter({
            v:3 for v in range(1,11)})
        histories={}
        for m,policy in arms.items():
            won,hist=play(physical,policy,Random(seed+10000000),
                          cards_per_turn=1,trace=True)
            wins[m][i]=int(won)
            histories[m]=hist
            assert len(hist)<=ROUNDS[players]
            if not won:
                assert len(hist)==ROUNDS[players]
            if i<audit:
                assert (independent_replay(physical,hist)>10)==won
            assert all(tuple(seat for seat,_v in moves)==tuple(range(players))
                       for _before,moves,_after in hist)
        for m in MODES:
            assert histories[m][:CUT[players]]==histories["cyclic"][:CUT[players]]
            different[m]+=int(histories[m]!=histories["cyclic"])
        won,hist=play(physical,champion,Random(seed+10000000),
                      cards_per_turn=1,trace=True)
        cwins[i]=int(won)
        if i<audit:
            assert (independent_replay(physical,hist)>10)==won
        for m in MODES:
            if wins[m][i]!=wins["cyclic"][i]:
                examples.setdefault(m+("_rescue" if wins[m][i] else "_regression"),seed)
        if (i+1)%100==0:
            print("H378_PROGRESS",players,offset,i+1,flush=True)
    return dict(experiment="H378",players=players,start=BASES[players]+offset,count=n,
                all_physical_replays=(audit==n),
                champion=dict(wins=sum(cwins),flags_hex=bytes(cwins).hex()),
                modes={m:dict(wins=sum(wins[m]),flags_hex=bytes(wins[m]).hex(),
                              divergent_traces=different[m],
                              paired_vs_cyclic=paired(wins[m],wins["cyclic"]),
                              paired_vs_avoid_seen=paired(wins[m],wins["avoid_seen"]),
                              paired_vs_champion=paired(wins[m],cwins))
                       for m in MODES},
                examples=examples,
                limitations="Development. No live hidden cards, no virgin holdouts, no champion promotion.")

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--players",type=int,choices=(4,5,6),required=True)
    p.add_argument("--offset",type=int,choices=(0,10000),required=True)
    args=p.parse_args()
    print("H378_COMPLETE "+json.dumps(cohort(args.players,args.offset),
                                      sort_keys=True),flush=True)
