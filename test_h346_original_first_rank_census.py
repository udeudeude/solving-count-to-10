"""Skeptical legality and diagnostic audit of registered H346 first-reveal study."""
import unittest
from random import Random
from game import deal
from h345_first_rank_occupancy_optimum import CAPS
from h346_original_first_rank_census import (
    STARTS,cohort,controlled_rank1_choice,paired_halfwidth)


class H346FirstRankTests(unittest.TestCase):
    def test_private_multiplicity_certificate_and_no_hidden(self):
        for players,caps in CAPS.items():
            for seed in range(20):
                hands=deal(players,Random(9100000+seed))
                self.assertEqual(tuple(map(len,hands)),caps)
                self.assertEqual(sum(h.count(1) for h in hands),3)
                for mode in ("H345_nominee_majority","H344_safe_nominee",
                             "all_private_majority","SIX_two_nominees"):
                    acts=[controlled_rank1_choice(tuple(h),i,mode)
                          for i,h in enumerate(hands)]
                    for i,(hand,act) in enumerate(zip(hands,acts)):
                        self.assertIn(act,hand)
                        m=hand.count(1)
                        expected={
                          "H345_nominee_majority":m>=2 or (m==1 and i==0),
                          "H344_safe_nominee":(m>=1 and i==0) or m==3,
                          "all_private_majority":m>=2,
                          "SIX_two_nominees":m>=2 or (m==1 and i in (0,1)),
                        }[mode]
                        self.assertEqual(act==1,expected)

    def test_one_nominee_never_spends_all_three_first_round_without_counting(self):
        for players in CAPS:
            for seed in range(250):
                hands=deal(players,Random(343462000+seed))
                plays=[controlled_rank1_choice(h,i,"H345_nominee_majority")
                       for i,h in enumerate(hands)]
                self.assertLessEqual(sum(p==1 for p in plays),2)

    def test_legal_new_small_original_cohorts(self):
        for players in CAPS:
            start=STARTS[players][0]
            r=cohort(players,start,3)
            self.assertEqual(r["counts"]["physical_original_deals"],3)
            self.assertEqual(r["deals"],3)
            with self.assertRaises(ValueError):
                cohort(players,start+1,3)
        self.assertEqual(paired_halfwidth(0,0,20),0)


if __name__=="__main__":
    unittest.main()
