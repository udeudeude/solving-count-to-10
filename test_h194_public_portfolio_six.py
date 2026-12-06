"""Skeptical SIX H194 original source-engine and posterior checks."""
import unittest
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from exact_public_team_six import exact_public_team_plan_six
from h194_public_portfolio_six import H194PortfolioSix

class H194Tests(unittest.TestCase):
    def test_predeclared_parameters_reject_drift(self):
        with self.assertRaises(ValueError):H194PortfolioSix(cap=2000)
        with self.assertRaises(ValueError):H194PortfolioSix(passes=3)

    def test_source_game_legal_and_opening_identical(self):
        for seed in (1946001,1946002,1946003):
            original=deal(6,Random(seed))
            self.assertEqual(tuple(map(len,original)),(5,)*6)
            a,x=play(original,champion_standard(6),Random(seed+10000),
                     trace=True,cards_per_turn=1)
            b,y=play(original,H194PortfolioSix(),Random(seed+10000),
                     trace=True,cards_per_turn=1)
            self.assertEqual(x[:3],y[:3])
            self.assertEqual(independent_replay(original,x)>10,a)
            self.assertEqual(independent_replay(original,y)>10,b)

    def test_original_physical_posterior_portfolio_dominates_one_start(self):
        for seed in (1946101,1946102,1946103):
            physical=deal(6,Random(seed))
            _,trace=play(physical,champion_standard(6),Random(seed+10000),
                         trace=True,cards_per_turn=1)
            if len(trace)<=3:continue
            h=tuple(trace[:3])
            old,mo,a=exact_public_team_plan_six(h,10000,2,"forward",
                                                  "h116","initial","baseline")
            new,mn,b=exact_public_team_plan_six(h,10000,2,"forward",
                                                  "h116","initial","portfolio")
            self.assertEqual(bool(old),bool(new))
            self.assertEqual(mo,mn)
            if new:self.assertGreaterEqual(b[2],a[2])

if __name__=="__main__":unittest.main()
