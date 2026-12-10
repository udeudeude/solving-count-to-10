"""Cross-count invariant: H373 reroute is exactly H219's same reference."""
import unittest
from collections import Counter
from random import Random
from game import deal,play
from h219_last_copy_guard import LastCopyGuard
from h373_private_safe_filler_standard import H373Opening,CUT,ROUNDS,SIZES
from final_round_reservation import independent_replay

class H379DuplicatePrevention(unittest.TestCase):
    def test_same_full_game_for_both_old_guard_modes_original_deals(self):
        for n in (4,5,6):
            for mode in ("obsolete_only","resource_reroute"):
                for k in range(6):
                    hands=deal(n,Random(20377900000+n*10000+k))
                    self.assertEqual(tuple(map(len,hands)),SIZES[n])
                    self.assertEqual(Counter(v for h in hands for v in h),
                                     Counter({v:3 for v in range(1,11)}))
                    old=LastCopyGuard(n,mode)
                    recent=H373Opening(n,mode)
                    a,ha=play(hands,old,Random(42),trace=True,cards_per_turn=1)
                    b,hb=play(hands,recent,Random(42),trace=True,cards_per_turn=1)
                    self.assertEqual((a,ha),(b,hb))
                    self.assertLessEqual(len(ha),ROUNDS[n])
                    self.assertEqual(independent_replay(hands,ha)>10,a)
                    for before,moves,after in ha:
                        self.assertEqual(tuple(seat for seat,_value in moves),
                                         tuple(range(n)))
    def test_registered_reference_identical_cuts(self):
        self.assertEqual((CUT[4],CUT[5],CUT[6]),(6,4,3))
        for n in (4,5,6):
            for mode in ("obsolete_only","resource_reroute"):
                h=(1,2,4,4,8)
                for seat in range(n):
                    x=LastCopyGuard(n,mode)(h,1,(),seat,Random(10))
                    y=H373Opening(n,mode)(h,1,(),seat,Random(99))
                    self.assertEqual(x,y)
                    self.assertIn(x,h)
if __name__=="__main__":
    unittest.main()
