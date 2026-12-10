"""H404 copies EXACT frozen search code and varies only prior source."""
import unittest
from random import Random
from game import deal,play
from h216_five_portfolio import H216FivePortfolio
from h396_five_early_window import h396_plan,H396Five
from h404_five_counterfactual_likelihood_ablation import (
    h404_plan,cohort,STARTS,GAMES)
class H404Tests(unittest.TestCase):
    def test_frozen_historical_seeds_only(self):
        self.assertEqual(STARTS,(20403400000,20403410000))
        with self.assertRaises(ValueError):cohort(20404400000,2,0)
        with self.assertRaises(ValueError):cohort(STARTS[0],301,0)
    def test_new_prior_exactly_matches_frozen_h396_planner(self):
        # Already observed and used, never a virgin holdout.
        for seed in (20403400068,20403400080,20403410008):
            hands=deal(5,Random(seed))
            _w,h=play(hands,H396Five(),Random(seed+10000000),
                      cards_per_turn=1,trace=True)
            if len(h)>=4 and h[3][2]<=10:
                a,b=h396_plan(tuple(h[:4])),h404_plan(tuple(h[:4]),True)
                self.assertEqual(a,b)
    def test_original_control_and_conditioned_both_supported(self):
        seed=20403400068
        hands=deal(5,Random(seed))
        _w,h=play(hands,H216FivePortfolio(),Random(seed+10000000),
                  cards_per_turn=1,trace=True)
        self.assertEqual(len(h),6)
        for conditioned in (True,False):
            tables,info=h404_plan(tuple(h[:4]),conditioned)
            if tables:self.assertEqual(len(tables),5)
            self.assertIn(info[-1],("exact_original_posterior","computational_fallback","rank_dead_or_already_done"))

if __name__=="__main__":unittest.main()
