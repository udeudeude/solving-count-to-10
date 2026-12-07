"""H220 original-deal coherent altered opening, independent skepticism."""
import unittest
from random import Random

from game import deal,play
from final_round_reservation import independent_replay
from h220_coherent_guard_four import (H220CoherentFour,SEEDS,cohort,h220_plan)
from h219_last_copy_guard import LastCopyGuard
from h128_four_true_prior import compatible


class H220Skeptic(unittest.TestCase):
    def test_public_own_hand_only_and_correct_changed_initial_prior(self):
        policy=H220CoherentFour()
        for k in range(9):
            seed=1413400000+k
            hands=deal(4,Random(seed))
            self.assertEqual(tuple(map(len,hands)),(8,8,7,7))
            won,trace=play(hands,policy,Random(seed+10000000),
                           trace=True,cards_per_turn=1)
            self.assertEqual(independent_replay(hands,trace)>10,won)
            for rnd,(_before,moves,_after) in enumerate(trace):
                self.assertEqual(tuple(s for s,_v in moves),
                                 (0,1,2,3) if rnd<7 else (0,1))
            if len(trace)>6:
                public=trace[:6]
                tab,(worlds,mass,old,new,_chosen)=h220_plan(public)
                self.assertGreater(worlds,0)
                self.assertLessEqual(old,new)
                self.assertLessEqual(new,mass)
                left=[list(h) for h in hands]
                for _before,moves,_after in public:
                    for s,v in moves:
                        left[s].remove(v)
                for s in (0,1):
                    own=tuple(sorted(left[s]))
                    self.assertTrue(compatible(public,s,own,
                                               LastCopyGuard(4,"obsolete_only")))
                    self.assertIn(own,tab[s])
                    self.assertEqual(dict(trace[6][1])[s],tab[s][own])

    def test_source_engine_all_three_standard_sizes(self):
        for players in (4,5,6):
            for k in range(4):
                hands=deal(players,Random(1413600000+players*100+k))
                self.assertEqual(tuple(map(len,hands)),
                                 {4:(8,8,7,7),5:(6,)*5,6:(5,)*6}[players])
                # H219 guard acts only on own cards plus public past for
                # each primary count. In FOUR, H220 gives legal terminal.
                rule=H220CoherentFour() if players==4 else LastCopyGuard(
                    players,"obsolete_only")
                won,trace=play(hands,rule,Random(0),trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(hands,trace)>10,won)
                for rnd,(_before,moves,_after) in enumerate(trace):
                    self.assertEqual(tuple(s for s,_v in moves),tuple(
                        seat for seat,h in enumerate(hands) if len(h)>rnd))

    def test_frozen_new_independent_development_seeds(self):
        self.assertEqual(SEEDS,(1411400000,1412400000))
        self.assertRaises(ValueError,cohort,1391400000,2)
        self.assertRaises(ValueError,cohort,SEEDS[0],401)
        self.assertRaises(ValueError,h220_plan,())


if __name__=="__main__":
    unittest.main()
