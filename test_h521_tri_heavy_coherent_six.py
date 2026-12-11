"""H521 skeptical real ORIGINAL SIX full-game and self-conditioned posterior."""
import unittest
from collections import Counter
from random import Random

from game import deal,play
from h519_tri_rank_safe_filler import private_move
from h521_tri_heavy_coherent_six import (
    STARTS,H521Opening,H521CoherentSix,h521_plan,trial,exact_p)
from exact_belief import prior_play_compatible

class H521Tests(unittest.TestCase):
    def test_original_private_first_row_matches_prospective_h519(self):
        for seed in (20410160000,20410160001,20410161000,20410161001):
            hands=deal(6,Random(seed))
            self.assertEqual(tuple(map(len,hands)),(5,)*6)
            self.assertEqual(Counter(v for h in hands for v in h),
                             Counter({v:3 for v in range(1,11)}))
            policy=H521Opening()
            for seat,h in enumerate(hands):
                want=private_move(tuple(h),seat,6,"tri_heavy")[0]
                self.assertEqual(want,policy(tuple(h),1,(),seat,Random(seed)))
                self.assertIn(want,h)

    def test_actual_changed_public_policy_is_fully_compatible(self):
        seed=STARTS[0]
        original=deal(6,Random(seed))
        won,hist=play(original,H521Opening(),Random(seed+10000000),
                      cards_per_turn=1,trace=True)
        self.assertEqual(len(hist),5 if not won else len(hist))
        if len(hist)>3:
            seen=hist[:3]
            remain=[list(h) for h in original]
            for _,row,_ in seen:
                for seat,value in row:
                    remain[seat].remove(value)
            for seat,h in enumerate(remain):
                self.assertTrue(prior_play_compatible(
                    H521Opening(),tuple(sorted(h)),seen,seat))
            tables,mass,stats=h521_plan(tuple(seen))
            if tables:
                self.assertGreater(mass,0)
                self.assertGreaterEqual(stats[2],stats[1])
                for seat,h in enumerate(remain):
                    self.assertIn(tuple(sorted(h)),tables[seat])

    def test_skeptical_small_original_cohort_physical(self):
        out=trial(STARTS[0],2,audit=2)
        self.assertEqual(out["games"],2)
        self.assertTrue(out["all_original_games_independently_replayed"])
        self.assertEqual(out["players"],6)
        self.assertEqual(set(out["flags_hex"]),{"H196","H521_weak","H521"})
        for mode,hx in out["flags_hex"].items():
            self.assertEqual(sum(bytes.fromhex(hx)),out["wins"][mode])
        with self.assertRaises(ValueError):
            trial(STARTS[0]+1,2)

    def test_exact_paired(self):
        self.assertEqual(exact_p(0,0),1.)
        self.assertEqual(exact_p(0,10),1/512)
        self.assertEqual(exact_p(4,4),1.)

if __name__=="__main__":
    unittest.main()
