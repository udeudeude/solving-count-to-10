"""H187: SIX H186 rotating last-copy charter with self-consistent public Bayes.

Every acting seat reads only own two cards, public attributed history and the
preannounced whole opening policy. The omniscient physical ceiling is OFFLINE.
"""
from collections import Counter
from dataclasses import dataclass
from random import Random
import argparse

from game import deal, play
from standard_champions import champion_standard
from h186_count_certificate_standard import CountCertificateCharter
from exact_public_team_six import exact_public_team_plan_six
from exact_belief import prior_play_compatible
from h150_fanout_prefix_ceiling import opening_only, fatal_public_rank
from h134_prefix_ceiling_standard import omniscient_two_rounds
from final_round_reservation import independent_replay
from last_copy_shield_standard import paired


@dataclass(frozen=True)
class H187CoherentCountSix:
    cap: int = 10000
    passes: int = 2

    def __post_init__(self):
        if self.cap not in (2000,10000) or self.passes not in (1,2):
            raise ValueError("only fixed publicly agreed SIX posterior computation")

    def __call__(self, hand, target, history, seat, rng):
        charter=CountCertificateCharter(6,"count_rotate_certificate")
        normal=charter(hand,target,history,seat,rng)
        if len(history)!=3 or len(hand)!=2:
            return normal
        tables,mass,stats=exact_public_team_plan_six(
            tuple(history),self.cap,self.passes,"forward",
            "h186_count_rotate_certificate","initial")
        if not tables:
            return normal
        pair=tuple(sorted(hand))
        if pair not in tables[seat]:
            raise AssertionError(("true private pair missing from correct H187 posterior",seat,pair))
        move=tables[seat][pair]
        if move not in hand:
            raise AssertionError("H187 proposed card not held by acting player")
        return move


def cohort(start,count,audit=5):
    if count<2 or not 0<=audit<=count:
        raise ValueError("invalid complete-game cohort size")
    charter=CountCertificateCharter(6,"count_rotate_certificate")
    arms={"champion":champion_standard(6),
          "charter_naive":charter,"charter_coherent":H187CoherentCountSix()}
    outcomes={k:bytearray(count) for k in arms}
    physical={k:bytearray(count) for k in arms}
    stats=Counter()
    witnesses={}
    for j in range(count):
        seed=start+j
        hands=deal(6,Random(seed))
        assert tuple(map(len,hands))==(5,)*6
        traces={}
        for name,policy in arms.items():
            won,trace=play(hands,policy,Random(seed+10000000),cards_per_turn=1,trace=True)
            outcomes[name][j]=int(won)
            traces[name]=trace
            openref=champion_standard(6) if name=="champion" else charter
            target,public,residual=opening_only(hands,6,openref)
            phys=omniscient_two_rounds(target,residual)
            physical[name][j]=int(phys)
            assert not won or phys
            assert not fatal_public_rank(target,public) or not phys
            assert trace[:len(public)]==public
            if j<audit:
                assert (independent_replay(hands,trace)>10)==won
                assert all(tuple(p for p,_v in moves)==tuple(range(6))
                           for _before,moves,_after in trace)
        assert traces["charter_naive"][:3]==traces["charter_coherent"][:3]
        assert physical["charter_naive"][j]==physical["charter_coherent"][j]
        if traces["champion"][:3]!=traces["charter_coherent"][:3]:
            stats["opening_changed"]+=1
        if len(traces["charter_coherent"])>3:
            prefix=tuple(traces["charter_coherent"][:3])
            tables,mass,info=exact_public_team_plan_six(
                prefix,10000,2,"forward","h186_count_rotate_certificate","initial")
            if tables:
                stats["posterior_planned"]+=1
                stats["posterior_objective_improved"]+=int(info[2]>info[1])
                assert 0<mass and info[2]>=info[1]
                if j<audit:
                    residual=[list(hand) for hand in hands]
                    for _before,moves,_after in prefix:
                        for seat,value in moves:
                            residual[seat].remove(value)
                    for seat,pair in enumerate(residual):
                        pair=tuple(sorted(pair))
                        assert prior_play_compatible(charter,pair,prefix,seat)
                        assert pair in tables[seat]
                        assert dict(traces["charter_coherent"][3][1])[seat]==tables[seat][pair]
            else:
                stats["posterior_skipped"]+=1
        for mode in ("charter_naive","charter_coherent"):
            if outcomes[mode][j] and not outcomes["champion"][j]:
                witnesses.setdefault(mode+"_rescue",seed)
            if outcomes["champion"][j] and not outcomes[mode][j]:
                witnesses.setdefault(mode+"_loss",seed)
        if (j+1)%100==0:
            print('H187_PROGRESS',start,j+1,flush=True)
    print('H187_COMPLETE',start,count,
          'actual_wins',{k:sum(v) for k,v in outcomes.items()},
          'physical_feasible',{k:sum(v) for k,v in physical.items()},
          'stats',dict(stats),'witnesses',witnesses,flush=True)
    for mode in ("charter_naive","charter_coherent"):
        r,l,d,h=paired(outcomes[mode],outcomes["champion"])
        print('H187_PAIRED',start,mode,'rescues',r,'regressions',l,
              'delta_pp',round(d,6),'half95_pp',round(h,6),flush=True)
    return outcomes,physical


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('start',type=int)
    parser.add_argument('count',type=int)
    parser.add_argument('--audit',type=int,default=5)
    a=parser.parse_args()
    cohort(a.start,a.count,a.audit)
