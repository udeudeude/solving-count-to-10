"""H638 exact changed-opening posterior and legal original SIX full-game skeptical tests."""
import unittest
from collections import Counter
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from h638_tiered_alternating_six import H638Opening,H638CoherentSix,h638_plan
from h637_tiered_filler_information import first_action
from h637_original_slot_weights import private_hands

class H638Tests(unittest.TestCase):
    def test_all_original_six_initial_hands(self):
        for seat in range(6):
            for counts,w in private_hands(5):
                hand=tuple(v for v,c in enumerate(counts,1) for _ in range(c))
                a=H638Opening()(hand,1,(),seat,Random(0))
                self.assertEqual(a,first_action(counts,seat,6,'alternating'))
                self.assertIn(a,hand)
    def test_early_changed_policy_and_replay(self):
        for j in range(5):
            original=deal(6,Random(20643960000+j))
            won,hist=play(original,H638CoherentSix(),Random(j),trace=True,cards_per_turn=1)
            self.assertEqual(independent_replay(original,hist)>10,won)
            self.assertLessEqual(len(hist),5)
            self.assertTrue(all(len(moves)==6 for _t,moves,_a in hist))
            self.assertEqual(tuple(v for _s,v in hist[0][1]),
                 tuple(H638Opening()(hand,1,(),seat,Random(0))
                       for seat,hand in enumerate(original)))
            if len(hist)>3:
                tables,mass,info=h638_plan(tuple(hist[:3]))
                self.assertGreaterEqual(mass,0)
    def test_posterior_reference_does_not_reuse_h196(self):
        import inspect
        from exact_public_team_six import exact_public_team_plan_six
        source=inspect.getsource(exact_public_team_plan_six)
        self.assertIn('h638_tiered_alternating',source)
        self.assertIn('H638Opening',source)
if __name__=='__main__':unittest.main()
