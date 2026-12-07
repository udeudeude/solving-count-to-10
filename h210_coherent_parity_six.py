"""H210 coherent exact initial-deal Bayesian terminal after H209 active signal.

The H209 opening is fully replayed under each hypothetical original deal.
Terminal tables depend only on prior public attributable moves, not opponents'
actual private hands. Development only, not a promoted SIX champion.
"""
import argparse
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from random import Random

from game import deal,play
from exact_belief import prior_play_compatible
from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from h134_prefix_ceiling_standard import omniscient_two_rounds
from h150_fanout_prefix_ceiling import opening_only
from h207_six_confirmation import exact_paired_p
from h209_active_parity_signal_standard import H209Signal, MODES
from h205_coherent_passive_six import H205CoherentPassiveSix
from standard_champions import champion_standard

SEEDS=(1270600000,1271600000)
COUNT=400
CAP=10000
PASSES=2


@lru_cache(maxsize=2)
def opening(mode):
    if mode not in MODES:
        raise ValueError("H210 original two preagreed signals only")
    return H209Signal(6,mode)


@dataclass(frozen=True)
class H210CoherentParitySix:
    mode: str = "odd_holder"
    cap: int = CAP
    passes: int = PASSES

    def __post_init__(self):
        if self.mode not in MODES or self.cap!=CAP or self.passes!=PASSES:
            raise ValueError("H210 frozen terminal planner parameters")

    def __call__(self,hand,target,history,seat,rng):
        ref=opening(self.mode)
        ordinary=ref(hand,target,history,seat,rng)
        if len(history)!=3 or len(hand)!=2:
            return ordinary
        tables,mass,stats=exact_public_team_plan_six(
            tuple(history),self.cap,self.passes,"best",
            "h210_parity_"+self.mode,"initial","portfolio")
        if not tables:
            return ordinary
        pair=tuple(sorted(hand))
        if pair not in tables[seat]:
            raise AssertionError(("H210 posterior excluded actual two-card hand",
                                  self.mode,seat,pair))
        choice=tables[seat][pair]
        if choice not in hand:
            raise AssertionError("H210 selected absent private card")
        return choice


def cohort(start,count=COUNT,audit=8):
    if start not in SEEDS or not 2 <= count <= COUNT or not 0<=audit<=count:
        raise ValueError("H210 frozen seeds, 2..400 paired physical games")
    arms={"champion":champion_standard(6),
          "trained":H205CoherentPassiveSix("trained")}
    for mode in MODES:
        arms["naive_"+mode]=opening(mode)
        arms["coherent_"+mode]=H210CoherentParitySix(mode)
    wins={name:bytearray(count) for name in arms}
    observations=Counter()
    witnesses={}
    for k in range(count):
        seed=start+k
        hands=deal(6,Random(seed))
        assert tuple(map(len,hands))==(5,)*6
        traces={}
        for name,policy in arms.items():
            win,history=play(hands,policy,Random(seed+10000000),
                             trace=True,cards_per_turn=1)
            wins[name][k]=int(win)
            traces[name]=history
            if k<audit or k%151==0:
                assert (independent_replay(hands,history)>10)==win
                assert all(tuple(seat for seat,_v in moves)==tuple(range(6))
                           for _target,moves,_after in history)
        for mode in MODES:
            coherent="coherent_"+mode
            naive="naive_"+mode
            assert traces[coherent][:3]==traces[naive][:3]
            observations[(mode,"opening_changed_vs_champion")]+=int(
                traces[coherent][:3]!=traces["champion"][:3])
            observations[(mode,"opening_changed_vs_trained")]+=int(
                traces[coherent][:3]!=traces["trained"][:3])
            if wins[coherent][k] and not wins["champion"][k]:
                witnesses.setdefault((mode,"rescue_champion"),seed)
            if wins["champion"][k] and not wins[coherent][k]:
                witnesses.setdefault((mode,"loss_champion"),seed)
            if wins[coherent][k] and not wins[naive][k]:
                witnesses.setdefault((mode,"posterior_rescue"),seed)
            if k<audit:
                target,initial,residual=opening_only(hands,6,opening(mode))
                assert tuple(initial)==traces[coherent][:len(initial)]
                upper=omniscient_two_rounds(target,residual)
                assert not wins[coherent][k] or upper
                if len(initial)==3 and target<=10:
                    for seat,pair in enumerate(residual):
                        assert prior_play_compatible(
                            opening(mode),tuple(sorted(pair)),initial,seat)
        if (k+1)%100==0:
            print("H210_PROGRESS",start,k+1,
                  {name:sum(x[:k+1]) for name,x in wins.items()},flush=True)
    print("H210_COMPLETE",start,count,"wins",
          {name:sum(x) for name,x in wins.items()},
          "diagnostics",{str(k):v for k,v in observations.items()},
          "witnesses",{str(k):v for k,v in witnesses.items()},flush=True)
    for mode in MODES:
        name="coherent_"+mode
        for control in ("champion","trained","naive_"+mode):
            r=sum(x and not y for x,y in zip(wins[name],wins[control]))
            l=sum(y and not x for x,y in zip(wins[name],wins[control]))
            print("H210_PAIRED",start,name,"vs",control,
                  "rescue",r,"regress",l,"delta_pp",100*(r-l)/count,
                  "exact_p",exact_paired_p(r,l),flush=True)
    return wins


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("start",type=int,choices=SEEDS)
    parser.add_argument("--count",type=int,default=COUNT)
    parser.add_argument("--audit",type=int,default=8)
    args=parser.parse_args()
    cohort(args.start,args.count,args.audit)
