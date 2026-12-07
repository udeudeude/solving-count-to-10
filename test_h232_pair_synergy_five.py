"""Skeptical independent verification of H232 two-seat payoff interactions."""
import unittest
from itertools import product
from random import Random

from game import deal,play
from final_round_reservation import independent_replay
from h216_five_portfolio import H216FivePortfolio, h216_five_plan
from h232_pair_synergy_five import (
    H232FivePairSynergy, best_two_flip, h232_five_plan,
    STARTS, COUNT, MAX_PAIR_MOVES, cohort)


def direct_score(worlds,options,current,winner):
    total=0
    for indices,w in worlds:
        actions=tuple(options[s][indices[s]][current[s][indices[s]]]
                      for s in range(len(options)))
        total+=w*winner(actions)
    return total


class H232Skeptic(unittest.TestCase):
    def test_pure_synergy_escapes_unilateral_local_optimum(self):
        worlds=[((0,0),7)]
        options=[[(1,2)],[(1,2)]]
        picks=[[0],[0]]
        winner=lambda actions:int(actions==(2,2))
        self.assertEqual(direct_score(worlds,options,picks,winner),0)
        self.assertEqual(best_two_flip(worlds,options,picks,winner),
                         (7,(0,0),(1,0)))
        for s in range(2):
            trial=[list(x) for x in picks]
            trial[s][0]=1
            self.assertEqual(direct_score(worlds,options,trial,winner),0)
        self.assertEqual(direct_score(worlds,options,[[1],[1]],winner),7)

    def test_gain_identity_vs_exhaustive_joint_rescoring(self):
        rng=Random(1643500001)
        options=[((1,2),(3,4)),((1,3),(2,4)),((1,4),(2,3))]
        worlds=[(tuple(ids),rng.randint(1,8)) for ids in product(range(2),repeat=3)]
        for trial_number in range(48):
            picks=[[rng.randrange(2) for _ in range(2)] for _ in range(3)]
            salt=rng.randrange(7)
            winner=lambda a:int((a[0]+2*a[1]+3*a[2]+salt)%5<2)
            original=direct_score(worlds,options,picks,winner)
            gain,a,b=best_two_flip(worlds,options,picks,winner)
            naive=0
            for s in range(3):
                for t in range(s+1,3):
                    for i in range(2):
                        for j in range(2):
                            candidate=[list(row) for row in picks]
                            candidate[s][i]^=1
                            candidate[t][j]^=1
                            naive=max(naive,direct_score(
                                worlds,options,candidate,winner)-original)
            self.assertEqual(gain,naive)
            if gain:
                candidate=[list(row) for row in picks]
                for s,ix in (a,b):
                    candidate[s][ix]^=1
                self.assertEqual(direct_score(
                    worlds,options,candidate,winner)-original,gain)

    def test_source_physical_privacy_posterior_and_opening(self):
        for k in range(5):
            seed=1643500000+k
            hands=deal(5,Random(seed))
            self.assertEqual(tuple(map(len,hands)),(6,)*5)
            a,ta=play(hands,H216FivePortfolio(),Random(seed+10000000),
                      trace=True,cards_per_turn=1)
            b,tb=play(hands,H232FivePairSynergy(),Random(seed+10000000),
                      trace=True,cards_per_turn=1)
            self.assertEqual(ta[:4],tb[:4])
            self.assertEqual(independent_replay(hands,ta)>10,a)
            self.assertEqual(independent_replay(hands,tb)>10,b)
            if len(ta)<=4:
                continue
            old,old_mass,old_stats=h216_five_plan(ta[:4])
            new,mass,(worlds,old_score,new_score,moves)=h232_five_plan(ta[:4])
            self.assertEqual(bool(old),bool(new))
            self.assertEqual(old_mass,mass)
            if not new:
                self.assertEqual(ta,tb)
                continue
            self.assertEqual(old_stats[0],worlds)
            self.assertEqual(old_stats[2],old_score)
            self.assertGreaterEqual(new_score,old_score)
            self.assertLessEqual(new_score,mass)
            self.assertLessEqual(moves,MAX_PAIR_MOVES)
            residual=[list(hand) for hand in hands]
            for _t,public_moves,_after in ta[:4]:
                for seat,value in public_moves:
                    residual[seat].remove(value)
            for seat in range(5):
                own=tuple(sorted(residual[seat]))
                self.assertIn(own,new[seat])
                self.assertIn(new[seat][own],own)
                self.assertEqual(dict(tb[4][1])[seat],new[seat][own])

    def test_registered_arms_and_original_primary_one_card_rules(self):
        self.assertEqual(STARTS,(1641500000,1642500000))
        self.assertEqual(COUNT,400)
        self.assertRaises(ValueError,h232_five_plan,())
        self.assertRaises(ValueError,cohort,1643500000,2)
        for p,expected in ((4,(8,8,7,7)),(5,(6,)*5),(6,(5,)*6)):
            hands=deal(p,Random(1643600000+p))
            self.assertEqual(tuple(map(len,hands)),expected)
            from standard_champions import champion_standard
            won,trace=play(hands,champion_standard(p),Random(19),
                           trace=True,cards_per_turn=1)
            self.assertEqual(independent_replay(hands,trace)>10,won)
            for r,(_t,moves,_u) in enumerate(trace):
                self.assertEqual(tuple(s for s,_v in moves),
                                 tuple(s for s,h in enumerate(hands)
                                       if r<len(h)))


if __name__=="__main__":
    unittest.main()
