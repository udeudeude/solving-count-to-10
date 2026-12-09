"""Independent skeptical checks for H335 original-deck public elector study."""
import unittest
from math import comb
from random import Random

from game import deal
from h333_public_nominee_census import public_owner, phasezero, train, TRAIN_N
from h335_independent_elector_crosscount import (
    STARTS, DEALS, evaluate, binomial_p_two_sided,
)

class H335IndependentChecks(unittest.TestCase):
    def test_stable_binomial_tail_matches_exact_small_integer_enum(self):
        for n in range(1,41):
            for a in range(n+1):
                b=n-a
                exact=min(1.0,2*sum(comb(n,j) for j in
                            range(min(a,b)+1))/(2**n))
                self.assertAlmostEqual(binomial_p_two_sided(a,b),
                                       exact,places=11)

    def test_only_original_legal_four_five_six_deals_and_public_replay(self):
        for n in (4,5,6):
            table=train(n,500)
            for i in range(20):
                seed=STARTS[n][0]+i
                physical=deal(n,Random(seed))
                state=phasezero(physical,seed)
                if state is None:continue
                public,copies=state
                self.assertEqual(sum(copies),3)
                for mode in ("fixed","seat_prior","public_card"):
                    nominee=public_owner(public,n,table,mode)
                    self.assertIn(nominee,range(n))
                    self.assertEqual(nominee,
                        public_owner(tuple(public),n,table,mode))

    def test_original_unseen_cohort_and_frozen_guardrails(self):
        for n in (4,5,6):
            outcome=evaluate(n,STARTS[n][0],100)
            c=outcome["counts"]
            self.assertEqual(c["deals"],100)
            self.assertGreater(c["phasezero"],0)
            self.assertLessEqual(c["phasezero"],100)
            for mode in ("fixed","seat_prior","public_card"):
                self.assertLessEqual(c[mode+"_hit"],c["phasezero"])
            self.assertFalse(outcome["actual_win_rates"])
            with self.assertRaises(ValueError):
                evaluate(n,STARTS[n][0]+1,100)
            with self.assertRaises(ValueError):
                evaluate(n,STARTS[n][0],DEALS+1)

if __name__=="__main__":unittest.main()
