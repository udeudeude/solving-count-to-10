"""H270 certified private rank ownership: frozen SIX full-game candidates."""
from dataclasses import dataclass
from collections import Counter
from random import Random
import argparse, json
from game import deal,play
from final_round_reservation import independent_replay
from h268_least_exposed_six import H268Coherent,public_owner
from h267_rotate_next_mutex import trigger,prior_trigger,mutex_action
from h196_bidirectional_six import H196BidirectionalSix
from exact_public_team_six import exact_public_team_plan_six
from h256_terminal_ten_public_lottery import paired_exact_p
from standard_champions import champion_standard,pre_h191_standard,pre_h126_six

MODES=("waiver","force")
SEEDS=(1901600000,1902600000)
GAMES=400

def certified_action(hand,intended,seat,owner,target,mode):
    if mode not in MODES or intended not in hand:
        raise ValueError("invalid mode or physically impossible move")
    conventional=mutex_action(hand,intended,seat,owner,target)
    if (seat!=owner and hand.count(target)==2
        and (mode=="force" or intended==target)):
        return target
    return conventional

@dataclass(frozen=True)
class H270Opening:
    mode:str
    def __post_init__(self):
        if self.mode not in MODES:raise ValueError("frozen H270 modes only")
    def __call__(self,hand,target,history,seat,rng):
        if not 0<=seat<6 or len(history)>2:
            raise ValueError("H270 reference only covers opening rounds 0-2")
        intended=pre_h191_standard(6)(hand,target,history,seat,rng)
        if not trigger(6,target,history):return intended
        return certified_action(hand,intended,seat,public_owner(target,history),
                                target,self.mode)

@dataclass(frozen=True)
class H270Coherent:
    mode:str
    def __post_init__(self):
        if self.mode not in MODES:raise ValueError("frozen H270 modes only")
    def __call__(self,hand,target,history,seat,rng):
        if len(history)<=2:
            return H270Opening(self.mode)(hand,target,history,seat,rng)
        if not prior_trigger(6,history):
            return H196BidirectionalSix()(hand,target,history,seat,rng)
        if len(history)==3 and len(hand)==2:
            tables,mass,diag=exact_public_team_plan_six(
                tuple(history),10000,2,"best","h270_"+self.mode,
                "initial","portfolio")
            if tables:
                own=tuple(sorted(hand))
                if own not in tables[seat]:
                    raise AssertionError(("H270 changed-policy posterior excluded true hand",
                                          self.mode,seat,own,diag))
                chosen=tables[seat][own]
                if chosen not in hand:raise AssertionError("nonphysical posterior play")
                return chosen
            return pre_h126_six()(hand,target,history,seat,rng)
        if len(hand)==1:return hand[0]
        return H270Opening(self.mode)(hand,target,history,seat,rng)

def cohort(start,n=GAMES):
    if start not in SEEDS or not 2<=n<=GAMES:
        raise ValueError("not a frozen H270 SIX cohort")
    counts=Counter(); witnesses={}
    for k in range(n):
        seed=start+k
        hands=deal(6,Random(seed))
        if tuple(map(len,hands))!=(5,)*6:
            raise AssertionError("original SIX hand geometry violated")
        trials=(("champion",champion_standard(6)),
                ("h268",H268Coherent()),
                ("waiver",H270Coherent("waiver")),
                ("force",H270Coherent("force")))
        worlds={}
        for label,policy in trials:
            won,trace=play(hands,policy,Random(seed+10000000),
                           cards_per_turn=1,trace=True)
            if (independent_replay(hands,trace)>10)!=won:
                raise AssertionError(("independent physical original replay",seed,label))
            if any(tuple(s for s,v in moves)!=tuple(range(6))
                   for _,moves,_ in trace):
                raise AssertionError(("missing/anonymous one-card play",seed,label))
            worlds[label]=(won,trace)
            counts[label+"_wins"]+=int(won)
        for label in ("h268",)+MODES:
            won,trace=worlds[label]
            if trace[:2]!=worlds["champion"][1][:2]:
                raise AssertionError(("changed opening before target",seed,label))
            counts[label+"_round3_changed"]+=int(
                trace[:3]!=worlds["champion"][1][:3])
            for ref in ("champion","h268"):
                old=worlds[ref][0]
                counts[label+"_rescue_vs_"+ref]+=int(won and not old)
                counts[label+"_regress_vs_"+ref]+=int(old and not won)
                if won and not old:
                    witnesses.setdefault(label+"_rescue_vs_"+ref,seed)
                if old and not won:
                    witnesses.setdefault(label+"_regress_vs_"+ref,seed)
        counts["games"]+=1
        ctrl=worlds["champion"][1]
        if len(ctrl)>2 and trigger(6,ctrl[2][0],ctrl[:2]):
            target=ctrl[2][0]
            residual=[list(h) for h in hands]
            for _,moves,_ in ctrl[:2]:
                for seat,v in moves:residual[seat].remove(v)
            owner=public_owner(target,ctrl[:2])
            double=any(s!=owner and h.count(target)==2
                       for s,h in enumerate(residual))
            counts["triggered"]+=1
            counts["owner_holds_target"]+=int(target in residual[owner])
            counts["nonowner_double_target"]+=int(double)
            counts["triggered_champion_loss"]+=int(not worlds["champion"][0])
            if double:witnesses.setdefault("double_target",seed)
        if (k+1)%100==0:print("H270_PROGRESS",start,k+1,flush=True)
    p={}
    for label in MODES:
        for ref in ("champion","h268"):
            r=counts[label+"_rescue_vs_"+ref]
            l=counts[label+"_regress_vs_"+ref]
            p[label+"_vs_"+ref]=paired_exact_p(r,l)
    out={"players":6,"start":start,"games":n,
         "counts":dict(sorted(counts.items())),
         "paired_p":p,"witnesses":witnesses}
    print("H270_COMPLETE",json.dumps(out,sort_keys=True),flush=True)
    return out

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("start",type=int)
    parser.add_argument("games",type=int,nargs="?",default=GAMES)
    args=parser.parse_args()
    cohort(args.start,args.games)
