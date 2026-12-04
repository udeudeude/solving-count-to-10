"""Penultimate-round public last-copy shield for FOUR/FIVE/SIX STANDARD.

A player should not spend the third and final physical copy of a future
number v if v >= current_target + number_of_active_seats. With one simultaneous
card per seat, v cannot be counted this round. The game would consequently
be unwinnable, even if all preceding values were uniquely revealed.

Only the PENULTIMATE decision round is modified. All earlier public action
likelihoods, FOUR rank deductions and FIVE/SIX Bayesian opening posteriors
remain those of the frozen champion. The following round is forced: any
surviving seat has exactly one card. No opponent hidden cards are consulted.

Exact *pointwise non-regression* theorem: on the first round when this shield
changes an action, the original strategy necessarily burns an irreplaceable
future value which cannot count then. Original terminal success = False,
regardless of the other players' actions. Thus the shield cannot turn an
original success into a loss. This does NOT promise a positive effect.
"""
from collections import Counter
from dataclasses import dataclass
from math import sqrt
from random import Random
from game import deal, play
from final_round_reservation import independent_replay

PENULTIMATE_ROUND = {4: 6, 5: 4, 6: 3}


def champion(players):
    if players == 4:
        from selective_prefetch_standard import arms
        return arms(4)["atleast1"]
    if players == 5:
        from fifth_five import FifthFive
        return FifthFive()
    if players == 6:
        from best_fourth_six import BestValueFourthSix
        return BestValueFourthSix()
    raise ValueError("one-card FOUR/FIVE/SIX STANDARD only")


@dataclass(frozen=True)
class LastCopyShield:
    players: int
    base: object

    def __call__(self, hand, target, history, player, rng):
        normal = self.base(hand, target, history, player, rng)
        if len(history) != PENULTIMATE_ROUND[self.players] or len(hand) != 2:
            return normal
        # If duplicate-only, an alternative physical value does not exist.
        distinct = set(hand)
        if len(distinct) != 2:
            return normal
        shown = Counter(v for _, moves, _ in history for _, v in moves)
        # Everyone is still active in the penultimate round, including the
        # shorter-hand seats in FOUR. Validate rather than assume it.
        active = self.players
        if shown[normal] != 2 or normal < target + active:
            return normal
        alternative = next(v for v in distinct if v != normal)
        return alternative


def paired(new, old):
    n = len(old)
    assert n > 1 and n == len(new)
    rescued = sum(a and not b for a, b in zip(new, old))
    regressed = sum(b and not a for a, b in zip(new, old))
    delta = (rescued - regressed) / n
    var = ((rescued + regressed)/n - delta*delta)*n/(n-1)
    return rescued, regressed, 100*delta, 196*sqrt(max(var,0)/n)


def cohort(players, start, count, audit=32):
    original = champion(players)
    shield = LastCopyShield(players, original)
    old, new = bytearray(count), bytearray(count)
    action_changes = 0
    altered_deals = 0
    witnesses = {}
    for k in range(count):
        seed = start+k
        hands = deal(players, Random(seed))
        a, trace_a = play(hands, original, Random(seed+10_000_000),
                          trace=True, cards_per_turn=1)
        b, trace_b = play(hands, shield, Random(seed+10_000_000),
                          trace=True, cards_per_turn=1)
        old[k], new[k] = a,b
        assert not (a and not b), ("NO-REGRET THEOREM VIOLATED", players,seed)
        if a != b:
            witnesses.setdefault("rescue",seed)
        if trace_a != trace_b:
            altered_deals += 1
            cutoff = PENULTIMATE_ROUND[players]
            assert trace_a[:cutoff] == trace_b[:cutoff], (players,seed)
            # An earlier transcript is fixed; every final-round hand is
            # compulsory. Every changed seat's old move was provably fatal.
            shown = Counter(v for _,moves,_ in trace_a[:cutoff] for _,v in moves)
            ta = dict(trace_a[cutoff][1])
            tb = dict(trace_b[cutoff][1])
            for p in ta:
                if ta[p] != tb[p]:
                    action_changes += 1
                    assert shown[ta[p]] == 2
                    assert ta[p] >= trace_a[cutoff][0]+players
                    assert not a
                    witnesses.setdefault("first_shield",seed)
        if k < audit:
            assert (independent_replay(hands,trace_a)>10)==a
            assert (independent_replay(hands,trace_b)>10)==b
            for trace in (trace_a,trace_b):
                rem = [list(h) for h in hands]
                for t,moves,after in trace:
                    assert [p for p,_ in moves] == [p for p,h in enumerate(rem) if h]
                    for p,v in moves:
                        assert v in rem[p]
                        rem[p].remove(v)
    r,l,delta,half=paired(new,old)
    print("LAST_COPY_SHIELD",players,start,count,
          "reference",sum(old),"shield",sum(new),
          "rescues",r,"regressions",l,"delta_pp",round(delta,6),
          "half95_pp",round(half,6),"altered_deals",altered_deals,
          "changed_actions",action_changes,
          "witnesses",witnesses,flush=True)
    return old,new


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("players",type=int,choices=(4,5,6))
    p.add_argument("start",type=int)
    p.add_argument("count",type=int)
    p.add_argument("--audit",type=int,default=32)
    a=p.parse_args()
    cohort(a.players,a.start,a.count,a.audit)
