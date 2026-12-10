"""H391 legal original strict/window audit seed gates and tiny replays."""
import unittest
from h391_early_window_census import CUT,ROWS,SEEDS,GAMES,cohort
from h390_private_time_windows import private_certificate

class StandardWindowAuditTests(unittest.TestCase):
    def test_frozen_disjoint_primary_deal_cohorts(self):
        self.assertEqual(set(SEEDS),{4,5,6})
        self.assertEqual(GAMES,10000)
        for p in (4,5,6):
            self.assertEqual(ROWS[p]-CUT[p],3)
            self.assertGreater(SEEDS[p][1]-SEEDS[p][0],GAMES)
            with self.assertRaises(ValueError):
                cohort(p,SEEDS[p][0]+1,2,0)
    def test_own_window_theorem_stronger_than_strict_m_equal_k(self):
        result=private_certificate(5,(5,6),4,3)
        self.assertEqual(result["status"],"forced")
        self.assertEqual(result["forced_now"],5)
        self.assertEqual(len((5,6)),2)
    def test_actual_4_5_6_origins_small_sample(self):
        for p in (4,5,6):
            result=cohort(p,SEEDS[p][0],2,2)
            self.assertEqual(result["players"],p)
            self.assertEqual(result["games"],2)
            self.assertEqual(result["independent_full_game_replay_sample"],2)

if __name__=="__main__":
    unittest.main()
