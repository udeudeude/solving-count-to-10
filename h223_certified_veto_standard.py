"""H223: certified-doomed future-last-copy terminal veto, FOUR/FIVE/SIX.

Unlike heuristic last-copy guards, this veto is a theorem-level pointwise
nonregression for original-source complete games. It only changes moves
already proved unable to lead to a win. It does not alter the first rounds
or reuse a Bayesian posterior on a changed opening.
"""
import argparse
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from random import Random

from final_round_reservation import independent_replay
from game import deal, play
from h202_zero_claim_rescue_standard import paired_p

CUT = {4:6,5:4,6:3}
SIZES = {4:(8,8,7,7),5:(6,)*5,6:(5,)*6}
STARTS = {4:(1531400000,1532400000),
          5:(1531500000,1532500000),
          6:(1531600000,1532600000)}
COUNT = 500


@lru_cache(maxsize=3)
def frozen_champion(players):
    if players==4:
        from h220_coherent_guard_four import H220CoherentFour
        return H220CoherentFour()
    if players==5:
        from h216_five_portfolio import H216FivePortfolio
        return H216FivePortfolio()
    if players==6:
        from h196_bidirectional_six import H196BidirectionalSix
        return H196BidirectionalSix()
    raise ValueError("only 4/5/6 STANDARD")


def certified_doomed(hand,target,history,chosen,active):
    """Return a proven certificate, or None. Never consult other hands.

    Proof: chosen y is the sole surviving future copy. In this round it
    cannot be counted if the whole target..y chain exceeds the active
    card capacity OR if actor's own hand monopolizes any predecessor k.
    If y is not counted this round, spending it makes future victory
    impossible. This is a necessary-condition certificate, not a guess.
    """
    if chosen not in hand or active<1 or not 1<=target<=10:
        raise ValueError("physical own chosen card, active players and target")
    spent=Counter(v for _before,moves,_after in history for _seat,v in moves)
    y=chosen
    if y<=target or spent[y]!=2:
        return None
    if y-target+1>active:
        return ("capacity",y,target,active)
    for k in range(target,y):
        remaining=3-spent[k]
        if remaining>0 and hand.count(k)==remaining:
            return ("monopoly",y,k,remaining)
    return None


@dataclass(frozen=True)
class H223CertifiedTerminal:
    players:int

    def __post_init__(self):
        if self.players not in CUT:
            raise ValueError("4/5/6 STANDARD only")

    def __call__(self,hand,target,history,seat,rng):
        old=frozen_champion(self.players)(hand,target,history,seat,rng)
        # Keep the original opening unchanged so its Bayesian posterior
        # is correctly conditioned. At the penultimate round only, the
        # local certificate can replace a doomed proposed action.
        if len(history)!=CUT[self.players] or len(set(hand))!=2:
            return old
        certificate=certified_doomed(
            hand,target,history,old,self.players)
        if not certificate:
            return old
        alternatives=sorted(set(hand)-{old})
        if len(alternatives)!=1:
            raise AssertionError("SIX/FIVE/FOUR exact two-card terminal invariant")
        return alternatives[0]


def cohort(players,start,count=COUNT):
    if players not in CUT or start not in STARTS[players] or not 2<=count<=COUNT:
        raise ValueError("only preregistered H223 count and seed blocks")
    baseline=frozen_champion(players)
    wrapped=H223CertifiedTerminal(players)
    outcomes={"old":bytearray(count),"veto":bytearray(count)}
    changed=Counter()
    witness={}
    for i in range(count):
        seed=start+i
        physical=deal(players,Random(seed))
        assert tuple(map(len,physical))==SIZES[players]
        oldwon,oldtrace=play(physical,baseline,Random(seed+10000000),
                             trace=True,cards_per_turn=1)
        newwon,newtrace=play(physical,wrapped,Random(seed+10000000),
                             trace=True,cards_per_turn=1)
        for name,won,trace in (("old",oldwon,oldtrace),("veto",newwon,newtrace)):
            outcomes[name][i]=int(won)
            assert (independent_replay(physical,trace)>10)==won,(seed,name)
            for roundnum,(_before,moves,_after) in enumerate(trace):
                expected=tuple(s for s,h in enumerate(physical) if len(h)>roundnum)
                assert tuple(s for s,_v in moves)==expected,(seed,name,roundnum)
        if oldtrace[:CUT[players]] != newtrace[:CUT[players]]:
            raise AssertionError(("changed original champion opening",seed,players))
        if oldwon and not newwon:
            raise AssertionError(("PROVEN nonregression theorem violated",players,seed))
        if oldtrace!=newtrace:
            changed["changed_game"]+=1
            witness.setdefault("first_changed",seed)
            if oldwon:
                raise AssertionError(("changed a winning old trace",players,seed))
        if newwon and not oldwon:
            witness.setdefault("rescue",seed)
        if len(oldtrace)>CUT[players]:
            left=[list(h) for h in physical]
            for _before,moves,_after in oldtrace[:CUT[players]]:
                for seat,v in moves:left[seat].remove(v)
            for seat,oldvalue in oldtrace[CUT[players]][1]:
                if len(left[seat])!=2:continue
                reason=certified_doomed(tuple(left[seat]),
                                        oldtrace[CUT[players]][0],
                                        oldtrace[:CUT[players]],oldvalue,players)
                if reason:
                    changed[reason[0]]+=1
                    witness.setdefault(reason[0],seed)
        if (i+1)%100==0:
            print("H223_PROGRESS",players,start,i+1,
                  {k:sum(v) for k,v in outcomes.items()},flush=True)
    rescues=sum(int(x and not y) for x,y in zip(outcomes["veto"],outcomes["old"]))
    losses=sum(int(y and not x) for x,y in zip(outcomes["veto"],outcomes["old"]))
    assert losses==0
    print("H223_COMPLETE",players,start,count,
          "actual_wins",{k:sum(v) for k,v in outcomes.items()},
          "rescues",rescues,"regressions",losses,
          "delta_pp",100*(rescues-losses)/count,
          "exact_paired_p",paired_p(rescues,losses),
          "certified",dict(changed),"witnesses",witness,flush=True)
    return outcomes


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("players",type=int,choices=(4,5,6))
    parser.add_argument("start",type=int)
    parser.add_argument("count",nargs="?",type=int,default=COUNT)
    a=parser.parse_args()
    cohort(a.players,a.start,a.count)
