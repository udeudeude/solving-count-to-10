"""H262 exact conditional monopoly and original model skeptics."""
import unittest
from collections import Counter
from random import Random

from game import deal,play
from final_round_reservation import independent_replay
from h128_four_true_prior import compatible
from h262_public_ten_mutex import (
    ten_mutex_decision,exact_mutex_geometry,H262Opening,
    H262CoherentFour,h262_plan,SEEDS,GAMES,cohort)


class H262SkepticalTests(unittest.TestCase):
    def test_exact_conditional_priority_holder_victory_all_private_allocations(self):
        allocations=exact_mutex_geometry()
        self.assertGreater(len(allocations),1)
        self.assertTrue(all(x["ten_count"]==1 for x in allocations))
        self.assertEqual(ten_mutex_decision((10,5),3,5),10)
        self.assertEqual(ten_mutex_decision((10,6),2,10),6)
        self.assertEqual(ten_mutex_decision((10,10),2,10),10)
        self.assertEqual(ten_mutex_decision((10,10),3,10),10)
        with self.assertRaises(ValueError):
            ten_mutex_decision((3,9),0,10)

    def test_all_actions_are_own_card_and_posterior_observationally_correct(self):
        for seed in (1803400011,1803400012,1803400013,1803400014):
            hands=deal(4,Random(seed))
            won,history=play(hands,H262CoherentFour(),
                             Random(seed+10_000_000),cards_per_turn=1,trace=True)
            self.assertEqual((independent_replay(hands,history)>10),won)
            if len(history)<7:continue
            table,info=h262_plan(history[:6])
            self.assertGreater(info[0],0)
            self.assertTrue(0<=info[2]<=info[1])
            for seat in range(4):
                residual=list(hands[seat])
                for _,plays,_ in history[:6]:
                    residual.remove(dict(plays)[seat])
                support=tuple(sorted(residual))
                self.assertTrue(compatible(history[:6],seat,support,H262Opening()))
                if seat<2:self.assertEqual(dict(history[6][1])[seat],table[seat][support])

    def test_registered_cohort_and_exact_replay(self):
        for start in SEEDS:
            r=cohort(start,3)
            self.assertEqual(r["counts"]["games"],3)
        with self.assertRaises(ValueError):
            cohort(SEEDS[0]+1,2)
        with self.assertRaises(ValueError):
            cohort(SEEDS[0],GAMES+1)


if __name__=="__main__":
    unittest.main()
