"""Independent skeptical source-path checks for H629 altered opening."""
import unittest
from random import Random
from collections import Counter
from game import deal,play
from h314_six_collision_firewall import H314Opening
from h629_one_nominee_low_six import H629Opening,H629CoherentSix,h629_plan
from exact_belief import prior_play_compatible
from final_round_reservation import independent_replay

class H629Tests(unittest.TestCase):
    def test_exact_single_nominee_difference_from_prior_h314(self):
        from standard_champions import pre_h191_standard
        for seed in range(300):
            hands=deal(6,Random(20633060000+seed))
            assert Counter(v for h in hands for v in h)==Counter({v:3 for v in range(1,11)})
            for seat,hand in enumerate(hands):
                a=H314Opening("low")(tuple(hand),1,(),seat,Random(0))
                b=H629Opening()(tuple(hand),1,(),seat,Random(0))
                self.assertIn(a,hand)
                self.assertIn(b,hand)
                if a!=b:
                    self.assertEqual(seat,3)
                    self.assertEqual(hand.count(1),1)
                    self.assertEqual(a,1)
                    self.assertNotEqual(b,1)
    def test_full_original_independent_replay_and_posterior(self):
        for seed in range(3):
            hands=deal(6,Random(20633070000+seed))
            won,history=play(hands,H629CoherentSix(),Random(seed+10000000),trace=True)
            self.assertEqual(independent_replay(hands,history)>10,won)
            self.assertTrue(all(tuple(s for s,_ in moves)==tuple(range(6))
                                for _t,moves,_a in history))
            self.assertLessEqual(len(history),5)
            if len(history)>3 and history[2][2]<=10:
                tables,_,_=h629_plan(tuple(history[:3]))
                residual=[list(h) for h in hands]
                for _t,row,_a in history[:3]:
                    for s,v in row:residual[s].remove(v)
                for s,hand in enumerate(residual):
                    self.assertTrue(prior_play_compatible(H629Opening(),tuple(sorted(hand)),history[:3],s))
                    if tables:self.assertIn(tuple(sorted(hand)),tables[s])

if __name__=="__main__":unittest.main()
