"""H139: coherent END-TO-END collision protocols with posterior-free terminal.

H138 one-round shadow savings may be illusory in complete games. Here all
4/5/6 policies run on their own modified full public histories. Their
terminal decision uses only an explicitly ANONYMOUS physical residual model,
not the historical original-opening-conditioned H129/H127/H126 posterior.
This model is not claimed to be the exact conditioned physical likelihood.
"""
import argparse
from collections import Counter
from dataclasses import dataclass
from random import Random

from anonymous_terminal_standard import anonymous_scores
from final_round_reservation import independent_replay
from game import deal, play
from h134_prefix_ceiling_standard import CUT, OPENINGS
from h138_collision_shadow_standard import MODES, alternative
from last_copy_shield_standard import paired
from standard_champions import champion_standard, pre_h141_five


@dataclass(frozen=True)
class CoherentCollisionStandard:
    players: int
    mode: str = "untouched"

    def __post_init__(self):
        if self.players not in CUT or self.mode not in (*MODES,"untouched"):
            raise ValueError("FOUR/FIVE/SIX and fixed modes only")

    def __call__(self, hand, target, history, player, rng):
        if len(history) < CUT[self.players]:
            # Frozen opening reference uses no terminal posterior at these
            # rounds; H139 never invokes this reference on altered terminals.
            original = OPENINGS[self.players]()(hand,target,history,player,rng)
            if original not in hand:
                raise AssertionError("frozen reference selected missing rank")
            if self.mode=="untouched":
                return original
            return alternative(hand,target,history,player,original,
                               self.players,self.mode)
        if len(history) == CUT[self.players] and len(set(hand)) == 2:
            # Every possible own-hand/public-state pair is physically legal.
            # We do NOT condition on the opponents' past actions under an
            # unrelated original-opening policy, avoiding silent likelihood
            # model drift when a rank-detour changes an earlier public play.
            scores,denominator=anonymous_scores(
                self.players,tuple(sorted(hand)),target,tuple(history))
            assert denominator>0
            return min(scores,key=lambda row:(-row[1],row[0]))[0]
        return min(hand)


def cohort(players,start,n,audit=6):
    if players not in CUT or n < 2 or not 0<=audit<=n:
        raise ValueError("primary STANDARD with n>=2")
    arms={"champion":(pre_h141_five() if players==5 else champion_standard(players))}
    arms.update({mode:CoherentCollisionStandard(players,mode)
                 for mode in ("untouched",*MODES)})
    out={mode:bytearray(n) for mode in arms}
    stats=Counter()
    witnesses={}
    for i in range(n):
        seed=start+i
        hands=deal(players,Random(seed))
        histories={}
        for mode,policy in arms.items():
            win,trace=play(hands,policy,Random(seed+10000000),
                           trace=True,cards_per_turn=1)
            out[mode][i]=win
            histories[mode]=trace
            if i<audit or (mode!="champion" and trace!=histories["champion"]):
                assert (independent_replay(hands,trace)>10)==win,(players,seed,mode)
                for r,(_before,moves,_after) in enumerate(trace):
                    assert tuple(p for p,_v in moves)==tuple(
                        p for p,h in enumerate(hands) if len(h)>r)
        assert (histories["untouched"][:CUT[players]]==
                histories["champion"][:CUT[players]])
        for mode in MODES:
            original=histories["untouched"]
            altered=histories[mode]
            if original[:CUT[players]]!=altered[:CUT[players]]:
                stats[mode+"_opening_changed"]+=1
                witnesses.setdefault(mode+"_opening_change",seed)
            if out[mode][i] and not out["untouched"][i]:
                witnesses.setdefault(mode+"_rescue_vs_anonymous",seed)
            if out["untouched"][i] and not out[mode][i]:
                witnesses.setdefault(mode+"_regress_vs_anonymous",seed)
        if (i+1)%100==0:
            print("H139_PROGRESS",players,start,i+1,
                  {k:sum(v) for k,v in out.items()},flush=True)
    print("H139_FULL",players,start,n,
          "wins",{k:sum(v) for k,v in out.items()},
          "stats",dict(stats),"witnesses",witnesses,flush=True)
    for arm in MODES:
        for comparator in ("untouched","champion"):
            r,l,delta,half=paired(out[arm],out[comparator])
            print("H139_PAIRED",players,start,n,arm,"vs",comparator,
                  "rescues",r,"regressions",l,"delta_pp",round(delta,6),
                  "half95_pp",round(half,6),flush=True)
    return out


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(4,5,6))
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=6)
    a=p.parse_args()
    cohort(a.players,a.start,a.count,a.audit)
