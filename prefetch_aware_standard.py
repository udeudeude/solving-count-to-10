"""Source-conditioned 'last-copy just-in-time' prefetch, FOUR/FIVE/SIX STANDARD.

An attributable play of target+1 may be a deliberate public-singleton
prefetch, NOT evidence of missing more preferred assigned values. Suppress
ranked absence inferences precisely in that recognizable ambiguous case.
No private information from other players is ever used.

Frozen fresh cohorts: 356400000, 357400000 (FOUR), 356500000
(FIVE), 356600000 (SIX). Original screen 353x is exploratory.
"""
from collections import Counter
from dataclasses import dataclass, field
from random import Random
from math import sqrt

from game import deal, play
from reverse_clock import MovingClock
from rank_absence_standard import RankedAbsenceClock, RankedPluralityRescue
from final_round_reservation import independent_replay
from singleton_recovery_standard import SingletonRecovery, paired


@dataclass(frozen=True)
class PrefetchAwareRankedClock(RankedAbsenceClock):
    """Only infer rank-preferred cards when no prefetch explains the play."""

    def public_absences(self, history):
        absent = [set() for _ in range(self.players)]
        shown = Counter()
        for r, (target, moves, _after) in enumerate(history):
            assigned = {v:self.owner(v,target,r,absent)
                        for v in range(target,11)}
            changes = [set() for _ in range(self.players)]
            for seat, played in moves:
                # The one-card future singleton is preempted even when the
                # seat holds preferred assigned future values. Thus NONE
                # of the usual rank absences follow from this selection.
                if played == target+1 and shown[played] == 2:
                    continue
                if played < target:
                    changes[seat].update(
                        v for v, owner in assigned.items()
                        if owner == seat)
                elif played >= target + self.horizon:
                    if assigned[played] == seat:
                        changes[seat].update(
                            v for v, owner in assigned.items()
                            if owner == seat and v < played)
                    else:
                        changes[seat].update(
                            v for v, owner in assigned.items()
                            if owner == seat)
            for seat in range(self.players):
                absent[seat].update(changes[seat])
            shown.update(v for _,v in moves)
        return absent


def candidate(players, advanced=False):
    if players==4:
        clock=PrefetchAwareRankedClock(4,step=-1,horizon=1,reroute="all")
        return SingletonRecovery(RankedPluralityRescue(baseline=clock),
                                 earliest_round=0,prefetch=1)
    if advanced and players==5:
        from fifth_five import FifthFive
        return SingletonRecovery(FifthFive(),earliest_round=4,prefetch=1)
    if advanced and players==6:
        from best_fourth_six import BestValueFourthSix
        return SingletonRecovery(BestValueFourthSix(),
                                 earliest_round=3,prefetch=1)
    return SingletonRecovery(MovingClock(players,step=-1,horizon=1,
                                         reroute="all"),prefetch=1)


def reference(players, advanced=False):
    if players==4: return RankedPluralityRescue()
    if advanced and players==5:
        from fifth_five import FifthFive
        return FifthFive()
    if advanced and players==6:
        from best_fourth_six import BestValueFourthSix
        return BestValueFourthSix()
    return MovingClock(players,step=-1,horizon=1,reroute="all")


def cohort(players,start,n,advanced=False,audit=30):
    baseline=reference(players,advanced)
    challenger=candidate(players,advanced)
    old,new=bytearray(n),bytearray(n)
    changes=0
    first={}
    unsound_naive=0
    for k in range(n):
        seed=start+k
        hands=deal(players,Random(seed))
        bw,bh=play(hands,baseline,trace=True,cards_per_turn=1)
        cw,ch=play(hands,challenger,trace=True,cards_per_turn=1)
        old[k],new[k]=bw,cw
        if ch!=bh:changes+=1
        if bw!=cw:first.setdefault("rescue" if cw else "regression",seed)
        if k<audit:
            assert (independent_replay(hands,bh)>10)==bw
            assert (independent_replay(hands,ch)>10)==cw
            if advanced and players in (5,6):
                early=4 if players==5 else 3
                assert bh[:early]==ch[:early]
            if players==4:
                # AUDITOR uses actual private hands; the policy never does.
                rem=[list(h) for h in hands]
                for r,(before,moves,after) in enumerate(ch):
                    assert [seat for seat,_ in moves] == [
                        seat for seat,h in enumerate(rem) if h]
                    for seat,value in moves:rem[seat].remove(value)
                    deductions=challenger.base.baseline.public_absences(ch[:r+1])
                    for seat,h in enumerate(rem):
                        assert not set(h).intersection(deductions[seat]),(
                            seed,r,seat,h,deductions[seat])
                    # Measure unsoundness of reusing OLD proof with this
                    # NEW signaling action. Never use this in live policy.
                    naive=baseline.baseline.public_absences(ch[:r+1])
                    unsound_naive+=sum(bool(set(h)&naive[seat])
                                      for seat,h in enumerate(rem))
    r,l,g,h=paired(new,old)
    print("PREFETCH_AWARE",players,start,n,"advanced",advanced,
          "reference",sum(old),"candidate",sum(new),
          "rescues",r,"regressions",l,"gain_pp",g,"95_half_pp",h,
          "changed_transcripts",changes,
          "naive_unsound_audit_incidents",unsound_naive,
          "first_rescue",first.get("rescue"),
          "first_regression",first.get("regression"),flush=True)
    return old,new


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(4,5,6))
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--advanced",action="store_true")
    p.add_argument("--audit",type=int,default=30)
    a=p.parse_args()
    cohort(a.players,a.start,a.count,advanced=a.advanced,audit=a.audit)
