"""Four-player exact endgame verifier, including uneven-hand and collision checks."""
import unittest
from collections import Counter
from itertools import product
from math import comb
from random import Random
from game import deal,play
from four_exact import champion,four_scores,FourExact
from exact_belief import candidate_pairs,prior_play_compatible
from bayesian_endgame import advance
from final_round_reservation import independent_replay


def state(seed):
    hands=deal(4,Random(seed))
    _,hist=play(hands,champion(),trace=True)
    if len(hist)<7:return None
    remaining=[list(h) for h in hands]
    for _,moves,_ in hist[:6]:
        for p,v in moves:
            remaining[p].remove(v)
    assert list(map(len,remaining))==[2,2,1,1]
    return hands,hist[:6],remaining


def brute(base,own,target,history,me):
    used=Counter(v for _,moves,_ in history for _,v in moves)
    alive=Counter({v:3-used[v] for v in range(1,11)})
    pool=alive-Counter(own)
    options=[]
    others=[p for p in range(4) if p!=me]
    pairs=candidate_pairs(list(pool.elements()))
    for p in others:
        pairs_or_single=pairs if p in (0,1) else [(v,) for v in pool]
        options.append([(choice,base(choice,target,history,p,Random(0)))
                        for choice in pairs_or_single
                        if prior_play_compatible(base,choice,history,p)])
    out=Counter()
    for options_combo in product(*options):
        used_now=Counter(v for (hand,_move) in options_combo for v in hand)
        if used_now!=pool:continue
        weight=1
        remaining=pool.copy()
        for hand,_ in options_combo:
            for v,n in Counter(hand).items():
                weight*=comb(remaining[v],n)
                remaining[v]-=n
        for card in own:
            first=[card]+[m for _,m in options_combo]
            after=advance(target,first)
            final=advance(after,list((alive-Counter(first)).elements()))
            out[card]+=weight*(final>10)
        out["total"]+=weight
    return out[own[0]],out[own[1]],out["total"]


class FourExactTests(unittest.TestCase):
    def test_exact_vs_independent_exhaustive_allocation(self):
        checked=0
        for seed in range(83200000,83200035):
            s=state(seed)
            if s is None:continue
            _,h,left=s
            if left[0][0]==left[0][1]:continue
            self.assertEqual(four_scores(champion(),left[0],h[-1][2],h,0),
                             brute(champion(),left[0],h[-1][2],h,0))
            checked+=1
        self.assertGreater(checked,8)

    def test_legal_game_replay_and_unequal_hands(self):
        base=champion()
        for seat in (0,1):
            policy=FourExact(base,seat)
            for seed in range(83200100,83200115):
                hands=deal(4,Random(seed))
                won,history=play(hands,policy,trace=True)
                self.assertEqual(independent_replay(hands,history)>10,won)
                self.assertEqual(sorted(len(x) for x in hands),[7,7,8,8])

    def test_expected_gain_nonnegative_for_selected_role(self):
        base=champion()
        for seat in (0,1):
            for seed in range(83200200,83200240):
                s=state(seed)
                if s is None:continue
                _,h,left=s
                hand=left[seat]
                if hand[0]==hand[1]:continue
                scores=four_scores(base,hand,h[-1][2],h,seat)
                old=base(hand,h[-1][2],h,seat,Random(0))
                new=FourExact(base,seat)(hand,h[-1][2],h,seat,Random(0))
                by={hand[0]:scores[0],hand[1]:scores[1]}
                self.assertGreaterEqual(by[new],by[old])

if __name__=="__main__":
    unittest.main()
