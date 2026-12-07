"""Independent skeptical controls for H217 champion-matched headroom."""
import unittest
from random import Random

from game import deal,play
from final_round_reservation import independent_replay
from h217_champion_headroom import (SIZES,SEEDS,audited_deal,cohort,h217_frozen_policy)
from standard_champions import champion_standard


class H217Skeptic(unittest.TestCase):
    def test_original_one_card_and_true_win_subset_feasible(self):
        for players in (4,5,6):
            for k in range(8):
                seed=1353600000+100*players+k
                hands=deal(players,Random(seed))
                self.assertEqual(tuple(map(len,hands)),SIZES[players])
                won,feasible,dead,trace=audited_deal(players,seed)
                self.assertLessEqual(won,feasible)
                self.assertFalse(dead and feasible)
                self.assertEqual((independent_replay(hands,trace)>10),bool(won))
                for r,(_before,moves,_after) in enumerate(trace):
                    self.assertEqual(tuple(p for p,_v in moves),tuple(
                        s for s,h in enumerate(hands) if len(h)>r))

    def test_no_holdout_leak_and_frozen_champions(self):
        self.assertRaises(ValueError,audited_deal,3,1353600000)
        self.assertRaises(ValueError,cohort,4,1353600000,2)
        self.assertEqual(SEEDS[4],(1351400000,1352400000))
        self.assertEqual(SEEDS[5],(1351500000,1352500000))
        self.assertEqual(SEEDS[6],(1351600000,1352600000))
        for players,name in ((4,"H220CoherentFour"),(5,"H216FivePortfolio"),
                             (6,"H196BidirectionalSix")):
            self.assertEqual(type(champion_standard(players)).__name__,name)
        for players,expected in ((4,"H189CountFour"),(5,"H188CountFive"),
                                 (6,"H196BidirectionalSix")):
            self.assertEqual(type(h217_frozen_policy(players)).__name__,expected)


if __name__=="__main__":
    unittest.main()
