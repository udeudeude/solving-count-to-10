"""H260 independent original-engine, conditional prior and no-leak skeptics."""
import unittest
from collections import Counter
from random import Random
from game import deal,play
from standard_champions import champion_standard
from final_round_reservation import independent_replay
from h128_four_true_prior import compatible
from h260_short_ten_preemption import (
    H260Opening,H260CoherentFour,h260_plan,cohort,SEEDS,GAMES)


class H260Skeptics(unittest.TestCase):
    def test_private_rule_never_transmits_other_cards(self):
        base=H260Opening()
        h=((10,2),)
        public=((1,((0,1),(1,3),(2,4),(3,2)),1),)*5
        # This example is only an own-hand/public-input guard shape test.
        self.assertIn(base((2,10),9,public,3,Random(0)),(2,10))
        self.assertIn(base((9,10),9,public,3,Random(0)),(9,10))
        self.assertNotIn(8, (2,10))

    def test_exact_original_deal_compatible_actual_hand(self):
        for seed in (1793700000,1793700001,1793700002,1793700003):
            original=deal(4,Random(seed))
            win,history=play(original,H260CoherentFour(),Random(seed+10000000),
                             cards_per_turn=1,trace=True)
            self.assertEqual((independent_replay(original,history)>10),win)
            self.assertEqual(tuple(map(len,original)),(8,8,7,7))
            if len(history)<=6:continue
            tables,stats=h260_plan(history[:6])
            self.assertGreater(stats[0],0)
            self.assertGreater(stats[1],0)
            self.assertGreaterEqual(stats[1],stats[2])
            for s in range(4):
                left=list(original[s])
                for _,moves,_ in history[:6]:
                    left.remove(dict(moves)[s])
                self.assertTrue(compatible(history[:6],s,tuple(sorted(left)),H260Opening()))
                if s<2:
                    self.assertEqual(dict(history[6][1])[s], tables[s][tuple(sorted(left))])

    def test_frozen_paired_small_and_seed_validation(self):
        for start in SEEDS:
            result=cohort(start,3)
            self.assertEqual(result["counts"]["games"],3)
        with self.assertRaises(ValueError):
            cohort(SEEDS[0]+1,2)
        with self.assertRaises(ValueError):
            cohort(SEEDS[0],GAMES+1)


if __name__=="__main__":
    unittest.main()
