"""H348: one rank-one singleton nominee, five protected opening ranks.

SIX STANDARD, original 30-card five-round game. Distinct from H317:
rank1 singleton charter has ONE nominee (seat0), not two (seats0/3);
ranks2..5 retain two nominated singleton custodians; rank6 becomes
unprotected so EVERY physically possible five-card own hand has a legal safe
first-round action. Two prospectively frozen filler modes compare preserving
H317's resource-aware first choice with active rank2 promotion. Rounds2/3
retain H196's original reference; round4 independently reconstructs exact
original-deal Bayesian likelihood under THIS changed three-round opening.
"""
import argparse
import json
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from math import comb
from random import Random

from game import deal, play
from h316_protected_rank_charters import charter_action
from h317_six_rank_firewall import H317CoherentSix
from standard_champions import champion_standard, pre_h191_standard, pre_h126_six
from exact_public_team_six import exact_public_team_plan_six
from exact_belief import prior_play_compatible
from final_round_reservation import independent_replay

MODES=("conserve","promote2")
STARTS=(13841000000,13842000000)
GAMES=300
CAP=10000
# Each of six seats has >=1 permission among ranks1..5.
# This is needed for legal five-card choices even if all private cards
# are distinct among these five protected ranks.
NOMINEES=((0,), (1,4), (2,5), (3,0), (4,1))
assert all(1<=len(v)<=2 for v in NOMINEES)
assert all(any(seat in v for v in NOMINEES) for seat in range(6))


def safe_values(hand, seat):
    """Private duplicate certificate or public seat nomination, rank1..5."""
    if not hand or not 0<=seat<6:
        raise ValueError("active original six-seat hand expected")
    return tuple(v for v in sorted(set(hand)) if v>5 or
                 hand.count(v)>=2 or seat in NOMINEES[v-1])


def first_card(hand, seat, mode):
    if mode not in MODES or len(hand)!=5 or not 0<=seat<6:
        raise ValueError("frozen H348 six-seat initial action")
    ones=hand.count(1)
    if ones>=2 or (ones==1 and seat==0):
        return 1
    allowed=tuple(v for v in safe_values(hand,seat) if v!=1)
    if not allowed:
        raise AssertionError(("safe covering charter has no filler",seat,hand))
    if mode=="promote2" and 2 in allowed:
        return 2
    # First try the old H317 resource-preserving charter's actual filler.
    old=charter_action(hand,seat,6,"duplicate_cyclic")
    if old in allowed:
        return old
    # The only lost H317 permission is a singleton 1 at seat3.
    # Prefer a duplicated alternative; it can never exhaust all three
    # copies of a protected rank in this opening.
    anchor=2+(3*seat%9)
    return min(allowed,key=lambda v:(hand.count(v)<2, (v-anchor)%9, v))


@dataclass(frozen=True)
class H348Opening:
    mode: str

    def __post_init__(self):
        if self.mode not in MODES:
            raise ValueError("H348 mode must be frozen")

    def __call__(self, hand, target, history, seat, rng):
        if not hand or not 0<=seat<6:
            raise ValueError("live private own hand only")
        if not history:
            if target!=1:raise AssertionError("original first target 1")
            return first_card(hand,seat,self.mode)
        if len(history)<3:
            return pre_h191_standard(6)(hand,target,history,seat,rng)
        return pre_h126_six()(hand,target,history,seat,rng)


@lru_cache(maxsize=192)
def h348_plan(public,mode):
    if len(public)!=3 or mode not in MODES:
        raise ValueError("public three-round prefix and fixed H348 mode required")
    return exact_public_team_plan_six(tuple(public), CAP, 2, "best",
                                      "h348_"+mode, "initial", "portfolio")


@dataclass(frozen=True)
class H348CoherentSix:
    mode: str

    def __post_init__(self):
        if self.mode not in MODES:
            raise ValueError("unknown frozen H348 full-game mode")

    def __call__(self,hand,target,history,seat,rng):
        opening=H348Opening(self.mode)
        if len(history)!=3 or len(hand)!=2:
            return opening(hand,target,history,seat,rng)
        tables,mass,info=h348_plan(tuple(history),self.mode)
        if not tables:
            return opening(hand,target,history,seat,rng)
        own=tuple(sorted(hand))
        if own not in tables[seat]:
            raise AssertionError(("true private H348 support excluded",seat,own))
        if not 0<=info[1]<=info[2]<=mass:
            raise AssertionError("H348 original-posterior objective regressed")
        selected=tables[seat][own]
        if selected not in hand:
            raise AssertionError("H348 attempted absent card")
        return selected


def exact_p(a,b):
    n=a+b
    return min(1.,2*sum(comb(n,j) for j in range(min(a,b)+1))/2**n) if n else 1.


def cohort(start,games=GAMES,audit=GAMES):
    if start not in STARTS or not 2<=games<=GAMES or not 0<=audit<=games:
        raise ValueError("frozen H348 independent original development only")
    policies={
        "H196":champion_standard(6),
        "H317_duplicate":H317CoherentSix("duplicate_cyclic"),
        "H348_conserve":H348CoherentSix("conserve"),
        "H348_promote2":H348CoherentSix("promote2"),
        "H348_conserve_weak":H348Opening("conserve")
    }
    stats=Counter()
    witnesses={}
    for i in range(games):
        seed=start+i
        original=deal(6,Random(seed))
        assert tuple(map(len,original))==(5,)*6
        assert Counter(v for hand in original for v in hand)==Counter(
            {v:3 for v in range(1,11)})
        outcomes={}
        transcripts={}
        for label,policy in policies.items():
            won,trace=play(original,policy,Random(seed+10_000_000),
                           cards_per_turn=1,trace=True)
            outcomes[label]=won
            transcripts[label]=trace
            if i<audit:
                assert (independent_replay(original,trace)>10)==won
            assert len(trace)<=5 and all(
                tuple(seat for seat,_ in moves)==tuple(range(6))
                for _,moves,_after in trace)
            stats[label+"_wins"]+=int(won)
            first=Counter(rank for seat,rank in trace[0][1])
            stats[label+"_first_rank1_counted"]+=int(first[1]==1)
            stats[label+"_first_rank1_collision"]+=int(first[1]>=2)
            stats[label+"_first_rank1_triple_doom"]+=int(first[1]==3)
            stats[label+"_first_rank2_counted"]+=int(first[2]==1)
            stats[label+"_first_chain_through2"]+=int(trace[0][2]>=3)
            stats[label+"_future_triple"]+=int(any(first[v]==3 for v in range(2,11)))
            if first[1]==3:
                witnesses.setdefault(label+"_rank1_doom",seed)
        for label in ("H348_conserve","H348_promote2"):
            trace=transcripts[label]
            counts=Counter(v for _,v in trace[0][1])
            if any(counts[v]>2 for v in range(1,6)):
                raise AssertionError(("H348 early protected rank exhausted",seed,label,counts))
            stats[label+"_first_modified_vs_H196"]+=int(
                trace[0]!=transcripts["H196"][0])
            stats[label+"_first_modified_vs_H317"]+=int(
                trace[0]!=transcripts["H317_duplicate"][0])
            assert trace[:3]==transcripts["H348_conserve_weak"][:3] if (
                label=="H348_conserve") else True
            baselines=["H196","H317_duplicate"]
            if label=="H348_conserve":
                baselines.append("H348_conserve_weak")
            else:
                baselines.append("H348_conserve")
            for base in baselines:
                pref=label+"_vs_"+base
                stats[pref+"_rescue"]+=int(outcomes[label] and not outcomes[base])
                stats[pref+"_regression"]+=int(outcomes[base] and not outcomes[label])
                if outcomes[label] and not outcomes[base]:
                    witnesses.setdefault(pref+"_rescue",seed)
                if outcomes[base] and not outcomes[label]:
                    witnesses.setdefault(pref+"_regression",seed)
            if len(trace)>3:
                prefix=tuple(trace[:3])
                tables,mass,info=h348_plan(prefix,label.replace("H348_",""))
                stats[label+"_plan_eligible"]+=int(bool(tables))
                stats[label+"_plan_capped"]+=int(not tables and info[0]>CAP)
                if tables:
                    stats[label+"_posterior_strict_gain"]+=int(info[2]>info[1])
                    if i<audit:
                        residual=[list(h) for h in original]
                        for _before,moves,_after in prefix:
                            for seat,v in moves:
                                residual[seat].remove(v)
                        for seat,hand in enumerate(residual):
                            own=tuple(sorted(hand))
                            assert prior_play_compatible(
                                H348Opening(label.replace("H348_","")),
                                own,prefix,seat)
                            assert own in tables[seat]
                            assert dict(trace[3][1])[seat]==tables[seat][own]
        stats["games"]+=1
        if (i+1)%50==0:
            print("H348_PROGRESS",start,i+1,
                  {key:stats[key+"_wins"] for key in policies},flush=True)
    paired={}
    for label in ("H348_conserve","H348_promote2"):
        paired[label]={}
        baselines=["H196","H317_duplicate"]
        baselines.append("H348_conserve_weak" if label=="H348_conserve"
                         else "H348_conserve")
        for base in baselines:
            pref=label+"_vs_"+base
            a,b=stats[pref+"_rescue"],stats[pref+"_regression"]
            paired[label][base]={"rescues":a,"regressions":b,
                                  "exact_two_sided_p":exact_p(a,b)}
    result={"start":start,"games":games,"players":6,"mode":"original full games",
            "untouched_holdouts_consumed":False,
            "full_independent_replay":audit==games,
            "counts":dict(sorted(stats.items())),"paired":paired,
            "witnesses":witnesses}
    print("H348_COMPLETE",json.dumps(result,sort_keys=True),flush=True)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("start",type=int,choices=STARTS)
    p.add_argument("games",nargs="?",type=int,default=GAMES)
    p.add_argument("--audit",type=int,default=GAMES)
    a=p.parse_args()
    cohort(a.start,a.games,a.audit)
