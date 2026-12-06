"""H183: optimal heterogeneous rank-one charters; legal STANDARD opening audit.

The mathematical result concerns independent *fixed seat-specific* Bernoulli
rank-one claim probabilities, NOT complete-game wins. Actual strategies see only
own cards, public attributable history, target and seat. An omniscient feasibility
audit is separate from decisions.
"""
from collections import Counter
from itertools import combinations
from math import comb
from random import Random
import argparse

from game import deal, play
from standard_champions import champion_standard
from h134_prefix_ceiling_standard import CUT, omniscient_two_rounds
from h150_fanout_prefix_ceiling import opening_only, fatal_public_rank
from final_round_reservation import independent_replay
from last_copy_shield_standard import paired

HANDS = {4: (8, 8, 7, 7), 5: (6,)*5, 6: (5,)*6}
CHARTERS = {4: (0,), 5: (0, 1), 6: (0, 1)}
MODES = ("fixed", "rotating", "fixed_certificate", "rotating_certificate")


def exactly_one_count(sizes, selected):
    """Number of three-rank-one placements with precisely one selected holder."""
    if sum(sizes) != 30 or any(s < 3 for s in sizes):
        raise ValueError("invalid physical hand sizes")
    if any(i not in range(len(sizes)) for i in selected):
        raise ValueError("invalid charter seat")
    selected = tuple(set(selected))
    total = sum(sizes[i] for i in selected)
    return sum(comb(30-total+sizes[i], 3)-comb(30-total, 3)
               for i in selected)


def global_fixed_optima(players):
    sizes = HANDS[players]
    scores = [(exactly_one_count(sizes, subset), subset)
              for n in range(players+1)
              for subset in combinations(range(players), n)]
    best = max(k for k,_ in scores)
    return best, tuple(s for k,s in scores if k == best)


class RoleCharter:
    """Preagreed rule: all actions depend only on permitted private/public data."""
    def __init__(self, players, mode):
        if players not in HANDS or mode not in MODES:
            raise ValueError("only 4/5/6 one-card STANDARD and frozen H183 modes")
        self.players = players
        self.mode = mode
        self.reference = champion_standard(players)

    def members(self, round_number):
        first = CHARTERS[self.players]
        if self.mode.startswith("rotating"):
            return tuple((round_number*len(first)+j)%self.players
                         for j in range(len(first)))
        return first

    def __call__(self, hand, target, history, seat, rng):
        if len(history) >= CUT[self.players]:
            return min(hand)  # Do not reuse incompatible old terminal posterior.
        if target == 1 and 1 in hand and "certificate" in self.mode:
            public_ones = sum(value==1 for _t, moves, _a in history
                              for _p, value in moves)
            if public_ones == 2:
                # The remaining one is physically unique, safe to claim.
                return 1
        usual = self.reference(hand, target, history, seat, rng)
        if target != 1 or 1 not in hand:
            return usual
        if not history or self.mode.startswith("rotating"):
            if seat in self.members(len(history)):
                return 1
            if usual == 1:
                alternatives = sorted(set(hand)-{1})
                assert alternatives
                counts = Counter(hand)
                duplicated = [x for x in alternatives if counts[x]>=2]
                return duplicated[0] if duplicated else alternatives[-1]
        return usual


def cohort(players, start, count, audit=5):
    if players not in HANDS or count < 2 or not 0 <= audit <= count:
        raise ValueError("invalid 4/5/6 physical cohort")
    arms={"champion": champion_standard(players)}
    arms.update({mode: RoleCharter(players, mode) for mode in MODES})
    feas={key:bytearray(count) for key in arms}
    singleton=Counter()
    changes=Counter()
    witness={}
    for k in range(count):
        seed=start+k
        hands=deal(players, Random(seed))
        assert tuple(map(len,hands))==HANDS[players]
        opening={}
        for name,policy in arms.items():
            target,hist,left=opening_only(hands,players,policy)
            possible=omniscient_two_rounds(target,left)
            assert not fatal_public_rank(target,hist) or not possible
            feas[name][k]=int(possible)
            opening[name]=hist
            singleton[name]+=int(bool(hist) and sum(v==1 for _seat,v in hist[0][1])==1)
            if k<audit:
                won,trace=play(hands,policy,Random(seed+10000000),cards_per_turn=1,trace=True)
                assert trace[:len(hist)]==hist
                assert (independent_replay(hands,trace)>10)==won
                assert not won or possible
        for mode in MODES:
            assert opening[mode]
            observed=sum(v==1 for _,v in opening[mode][0][1])
            intended=sum(1 for i in CHARTERS[players] if 1 in hands[i])
            assert observed==intended, (players,seed,mode,observed,intended)
            changes[mode]+=int(opening[mode][0]!=opening['champion'][0])
            if feas[mode][k] and not feas['champion'][k]:
                witness.setdefault(mode+'_rescue',seed)
            if feas['champion'][k] and not feas[mode][k]:
                witness.setdefault(mode+'_loss',seed)
        if (k+1)%500==0:
            print('H183_PROGRESS',players,start,k+1,flush=True)
    print('H183_RESULT',players,start,count,'feasible',
          {k:sum(v) for k,v in feas.items()},'first_rank1_singleton',dict(singleton),
          'first_round_changed',dict(changes),'witness',witness,flush=True)
    for mode in MODES:
        r,l,d,h=paired(feas[mode],feas['champion'])
        print('H183_PAIRED',players,start,mode,'rescues',r,'regressions',l,
              'delta_pp',round(d,6),'half95_pp',round(h,6),flush=True)
    return feas


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('players',type=int,choices=(4,5,6))
    parser.add_argument('start',type=int)
    parser.add_argument('count',type=int)
    parser.add_argument('--audit',type=int,default=5)
    args=parser.parse_args()
    cohort(args.players,args.start,args.count,args.audit)
