"""Skeptical H176 rule and original SIX engine posterior checks."""
import unittest
from random import Random
from game import deal
from h171_first_round_scout import feature
from standard_champions import pre_h126_six
from h176_selective_six import (
    H176Opening,H176CorrectedSix,SELECTED_FEATURE,cohort)
from h150_fanout_prefix_ceiling import opening_only
from exact_public_team_six import exact_public_team_plan_six

class H176Tests(unittest.TestCase):
    def test_first_action_legality_and_private_gating(self):
        found=0
        for seed in range(150):
            hands=deal(6,Random(983000000+seed))
            for seat,hand in enumerate(hands):
                before=pre_h126_six()(tuple(hand),1,(),seat,Random(0))
                after=H176Opening()(tuple(hand),1,(),seat,Random(0))
                self.assertIn(after,hand)
                if before!=after:
                    found+=1
                    self.assertEqual(seat,0)
                    self.assertEqual(feature(tuple(hand),before),SELECTED_FEATURE)
                if seat!=0:
                    self.assertEqual(before,after)
        self.assertGreater(found,0)

    def test_no_access_to_other_private_hands(self):
        for seed in range(45):
            physical=deal(6,Random(983100000+seed))
            own=tuple(physical[0])
            self.assertEqual(H176Opening()(own,1,(),0,Random(0)),
                             H176Opening()(tuple(reversed(own)),1,(),0,Random(0)))

    def test_exact_public_original_prior_and_engine(self):
        # This checks an actual source history generated under the NEW
        # selective opening, without changing H116/H126 historical planners.
        for seed in range(15):
            physical=deal(6,Random(983200000+seed))
            state=opening_only(physical,6,H176Opening())
            if len(state[1])!=3 or state[0]>10:
                continue
            tables,mass,stats=exact_public_team_plan_six(
                state[1],10000,2,"forward","h176_high_singleton","initial")
            if tables:
                self.assertGreater(mass,0)
                self.assertGreaterEqual(stats[2],stats[1])
                for seat,pair in enumerate(state[2]):
                    self.assertIn(tuple(sorted(pair)),tables[seat])
            break
        else:
            self.fail("no usable sampled public prefix")

    def test_two_true_physical_games(self):
        out,phys=cohort(983900000,2,audit=2)
        for name in out:
            self.assertLessEqual(sum(out[name]),sum(phys[name]))

if __name__=="__main__":
    unittest.main()
