"""H171: learned own-hand first-round scout; offline physical-feasibility study."""
import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
from math import ceil, sqrt
from random import Random
from game import deal, play
from h134_prefix_ceiling_standard import CUT, omniscient_two_rounds
from h150_fanout_prefix_ceiling import opening_only, fatal_public_rank
from h170_opening_repair_radius import modified_prefix, opening_is_possible
from final_round_reservation import independent_replay
from last_copy_shield_standard import paired
from standard_champions import champion_standard

MODES = ("baseline","target","near_spare","far_spare",
         "high_future","low_future","high_singleton")

def feature(hand, normal):
    counts = Counter(hand)
    bucket = "target" if normal == 1 else "low" if normal <= 3 else "high"
    return (bucket, min(counts[1], 2),
            int(any(counts[v] >= 2 for v in range(2,11))))

def action(hand, normal, mode):
    if mode not in MODES or not hand or normal not in hand:
        raise ValueError("bad mode or nonphysical normal action")
    counts = Counter(hand)
    future = sorted(v for v in counts if v > 1)
    spare = [v for v in future if counts[v] >= 2]
    singles = [v for v in future if counts[v] == 1]
    options = {
        "baseline":normal,
        "target":1 if counts[1] else normal,
        "near_spare":spare[0] if spare else normal,
        "far_spare":spare[-1] if spare else normal,
        "high_future":future[-1] if future else normal,
        "low_future":future[0] if future else normal,
        "high_singleton":singles[-1] if singles else normal
    }
    return options[mode]

@dataclass
class Scout:
    players:int
    rules:dict
    override:str=""
    def __post_init__(self):
        if self.players not in CUT or (self.override and self.override not in MODES):
            raise ValueError("4/5/6 only")
        self.original=champion_standard(self.players)
    def __call__(self,hand,target,history,seat,rng):
        if len(history)>=CUT[self.players]:
            # Never invoke an old opening-conditioned posterior on a new history.
            return min(hand)
        normal=self.original(hand,target,history,seat,rng)
        if history or seat!=0:
            return normal
        return action(hand,normal,
            self.override or self.rules.get(feature(hand,normal),"baseline"))

def train(players,start,n,min_support=24):
    if players not in CUT or n<50 or min_support<2:
        raise ValueError("bad training count")
    original=champion_standard(players)
    groups=defaultdict(lambda: {mode:Counter() for mode in MODES})
    baseline_count=0
    for i in range(n):
        hands=deal(players,Random(start+i))
        normal_state=opening_only(hands,players,original)
        assert normal_state==modified_prefix(hands,players,original)
        feasible=opening_is_possible(normal_state)
        baseline_count+=int(feasible)
        normal=dict(normal_state[1][0][1])[0]
        code=feature(hands[0],normal)
        values={}
        for selected in {action(hands[0],normal,m) for m in MODES}:
            new=(normal_state if selected==normal else
                 modified_prefix(hands,players,original,((0,0,selected),)))
            values[selected]=int(opening_is_possible(new))
        for mode in MODES:
            observed=values[action(hands[0],normal,mode)]
            row=groups[code][mode]
            row["n"]+=1
            row["rescues"]+=int(observed and not feasible)
            row["losses"]+=int(feasible and not observed)
    aggressive,guarded={},{}
    evidence={}
    for code,arm in sorted(groups.items()):
        eligible=sorted(
            ((arm[m]["rescues"]-arm[m]["losses"],-MODES.index(m),m,
              arm[m]["rescues"]+arm[m]["losses"]) for m in MODES[1:]),
            reverse=True)
        gain,_tie,best,discordant=eligible[0]
        sample=arm["baseline"]["n"]
        evidence[str(code)]={"n":sample,"mode":best,"net":gain,
            "rescues":arm[best]["rescues"],"losses":arm[best]["losses"]}
        if sample>=min_support and gain>=max(2,ceil(0.0125*sample)):
            aggressive[code]=best
        if sample>=min_support and gain>=3 and gain>1.645*sqrt(discordant):
            guarded[code]=best
    print("H171_TRAIN",players,start,n,"baseline_feasible",baseline_count,
          "aggressive",{str(k):v for k,v in sorted(aggressive.items())},
          "guarded",{str(k):v for k,v in sorted(guarded.items())},
          "groups",evidence,flush=True)
    return aggressive,guarded,evidence

def cohort(players,train_start,train_n,test_start,test_n,audit=4):
    if players not in CUT or train_n<50 or test_n<2 or not 0<=audit<=test_n:
        raise ValueError("invalid study parameters")
    if max(train_start,test_start)<min(train_start+train_n,test_start+test_n):
        raise ValueError("train/test seed overlap")
    aggressive,guarded,_=train(players,train_start,train_n)
    arms={"champion":champion_standard(players),
          "learned_aggressive":Scout(players,aggressive),
          "learned_guarded":Scout(players,guarded),
          "always_target":Scout(players,{},"target"),
          "always_far_spare":Scout(players,{},"far_spare"),
          "always_high":Scout(players,{},"high_future")}
    outcomes={k:bytearray(test_n) for k in arms}
    counts=Counter()
    witnesses={}
    for i in range(test_n):
        seed=test_start+i
        hands=deal(players,Random(seed))
        assert tuple(map(len,hands))==(
            (8,8,7,7) if players==4 else (30//players,)*players)
        histories={}
        for name,policy in arms.items():
            state=opening_only(hands,players,policy)
            feasible=omniscient_two_rounds(state[0],state[2])
            assert feasible==opening_is_possible(state)
            dead=fatal_public_rank(state[0],state[1])
            assert not dead or not feasible
            outcomes[name][i]=int(feasible)
            histories[name]=state[1]
            counts[name+"_public_fatal"]+=int(dead)
            counts[name+"_won_early"]+=int(state[0]>10)
            if i<audit:
                # Live original game independently checks the full actual
                # legal history, but uses a common anonymous post-cut policy.
                live=Scout(players,{}) if name=="champion" else policy
                won,trace=play(hands,live,Random(seed+10000000),
                               trace=True,cards_per_turn=1)
                assert trace[:len(state[1])]==state[1]
                assert (independent_replay(hands,trace)>10)==won
                assert not won or feasible
                for r,(_t,moves,_u) in enumerate(trace):
                    assert tuple(s for s,_v in moves)==tuple(
                        s for s,h in enumerate(hands) if len(h)>r)
        for name in arms:
            if name=="champion":continue
            if histories[name]!=histories["champion"]:
                counts[name+"_changed"]+=1
                witnesses.setdefault(name+"_changed",seed)
            if outcomes[name][i] and not outcomes["champion"][i]:
                witnesses.setdefault(name+"_rescue",seed)
            if outcomes["champion"][i] and not outcomes[name][i]:
                witnesses.setdefault(name+"_regression",seed)
        if (i+1)%250==0:
            print("H171_PROGRESS",players,test_start,i+1,
                  {name:sum(x[:i+1]) for name,x in outcomes.items()},
                  flush=True)
    print("H171_HOLDOUT",players,train_start,train_n,test_start,test_n,
          "feasible",{name:sum(x) for name,x in outcomes.items()},
          "counts",dict(counts),"witnesses",witnesses,flush=True)
    for name in arms:
        if name=="champion":continue
        rescues,losses,delta,half=paired(outcomes[name],outcomes["champion"])
        print("H171_PAIRED",players,test_start,test_n,name,
              "rescues",rescues,"losses",losses,
              "delta_pp",round(delta,6),"half95_pp",round(half,6),
              flush=True)
    return outcomes

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(4,5,6))
    p.add_argument("train_start",type=int)
    p.add_argument("train_n",type=int)
    p.add_argument("test_start",type=int)
    p.add_argument("test_n",type=int)
    p.add_argument("--audit",type=int,default=4)
    a=p.parse_args()
    cohort(a.players,a.train_start,a.train_n,a.test_start,a.test_n,a.audit)
