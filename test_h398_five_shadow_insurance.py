"""H398 independent true-original FIVE and private-memory skeptical tests."""
import unittest
from random import Random

from game import deal,play
from final_round_reservation import independent_replay
from h216_five_portfolio import H216FivePortfolio
from h396_five_early_window import H396Five
from h398_five_shadow_insurance import (
    H398ShadowFive,cohort,STARTS,GAMES)

class H398Tests(unittest.TestCase):
    def test_disjoint_frozen_development(self):
        self.assertEqual(len(STARTS),2)
        self.assertGreaterEqual(STARTS[1]-STARTS[0],GAMES)
        with self.assertRaises(ValueError):
            cohort(STARTS[0]+1,2,0)

    def test_original_complete_games_and_private_memory(self):
        # These are old H391 diagnostic records, NOT H398 trial seeds.
        for seed in (20403000047,20403000048,20403000049):
            physical=deal(5,Random(seed))
            policy=H398ShadowFive()
            b,hb=play(physical,H216FivePortfolio(),Random(seed+10000000),
                      cards_per_turn=1,trace=True)
            n,hn=play(physical,policy,Random(seed+10000000),
                      cards_per_turn=1,trace=True)
            self.assertEqual(hb[:3],hn[:3])
            self.assertEqual(independent_replay(physical,hb)>10,b)
            self.assertEqual(independent_replay(physical,hn)>10,n)
            self.assertTrue(not b or n)
            self.assertEqual(set(policy.changed_by_seat),set(range(5))
                             if len(hn)>=4 else set())
            self.assertEqual(len(hn)<=6,True)

    def test_opening_is_h396_frozen_and_shadow_is_h216_on_intact_path(self):
        for seed in (20403000047,20403000048):
            physical=deal(5,Random(seed))
            policy=H398ShadowFive()
            _w,trace=play(physical,policy,Random(seed+10000000),
                           cards_per_turn=1,trace=True)
            _wb,bayes_trace=play(physical,H396Five("bayes"),
                           Random(seed+10000000),
                           cards_per_turn=1,trace=True)
            self.assertEqual(trace[:4],bayes_trace[:4])
            if len(trace)>4 and not any(policy.changed_by_seat.values()):
                # On an entirely unchanged public prefix all five seats
                # follow precisely the frozen old terminal instructions.
                _wo,old_trace=play(physical,H216FivePortfolio(),
                             Random(seed+10000000),
                             cards_per_turn=1,trace=True)
                self.assertEqual(trace,old_trace)

if __name__=="__main__":
    unittest.main()
