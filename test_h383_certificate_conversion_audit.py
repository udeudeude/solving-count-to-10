"""H383 independent endgame search and sound offline/source isolation."""
import unittest
from h383_certificate_conversion_audit import one_seat_repair,residual_after
from h134_prefix_ceiling_standard import omniscient_two_rounds


class H383Tests(unittest.TestCase):
    def test_genuinely_repairable_five_schedule(self):
        r=((7,8),(9,2),(10,3),(1,4),(5,6))
        baseline=((0,8),(1,2),(2,3),(3,1),(4,5))
        repair=one_seat_repair(5,7,r,baseline)
        self.assertIn((0,7),repair)
        self.assertTrue(omniscient_two_rounds(7,r))

    def test_four_no_invented_eighth_round(self):
        r=((9,10),(1,2),(3,4),(5,6))
        baseline=((0,9),(1,1),(2,3),(3,5))
        self.assertEqual(one_seat_repair(4,10,r,baseline),((0,10),))
        self.assertTrue(omniscient_two_rounds(10,r))

    def test_two_round_counterexample_nonrepairable(self):
        r=((7,8),(3,9),(4,10),(5,10),(1,6))
        baseline=((0,7),(1,3),(2,4),(3,5),(4,6))
        self.assertFalse(omniscient_two_rounds(3,r))
        self.assertEqual(one_seat_repair(5,3,r,baseline),())

    def test_physical_prefix_removal_and_no_early_deal_peeking(self):
        r=residual_after(((2,3,3),(1,4)),(
            (1,((0,3),(1,1)),1),))
        self.assertEqual(r,((2,3),(4,)))
        self.assertNotIn("original",one_seat_repair.__code__.co_varnames)

if __name__=="__main__":
    unittest.main()
