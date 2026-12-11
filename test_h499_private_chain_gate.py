"""Independent certificate and legal-choice checks for H499."""
import unittest
from h499_private_chain_gate import gate_choice, PrivateGate, PHASE, BLOCKS
from game import deal, play, lowest
from random import Random


def past(two_ranks):
    # Two public copies per rank, across two attributable earlier rows.
    return tuple((1, ((0,v),), 1) for v in two_ranks for _ in range(2))


class PrivateGateTests(unittest.TestCase):
    def test_private_double_monopoly_hard_stop(self):
        h=(5,8)
        earlier=past((5,8))
        self.assertEqual(gate_choice("double_cert_current",h,5,earlier,8)[0],5)
        self.assertEqual(gate_choice("double_cert_gap",h,5,earlier,8)[0],5)
        self.assertEqual(gate_choice("gap_cert_any_future",h,5,earlier,8)[0],5)
        self.assertEqual(gate_choice("champion",h,5,earlier,8)[0],8)
    def test_intermediate_rank_and_risk_arm(self):
        earlier=past((6,8))
        self.assertEqual(gate_choice("double_cert_current",(6,8),5,earlier,8)[0],8)
        self.assertEqual(gate_choice("double_cert_gap",(6,8),5,earlier,8)[0],6)
        no_future_certificate=past((6,))
        self.assertEqual(gate_choice("double_cert_gap",(6,8),5,no_future_certificate,8)[0],8)
        self.assertEqual(gate_choice("gap_cert_any_future",(6,8),5,no_future_certificate,8)[0],6)
    def test_never_use_a_card_not_in_private_hand(self):
        for mode in ("double_cert_current","double_cert_gap","gap_cert_any_future"):
            for hand in ((1,8),(5,8),(6,8),(8,8),(8,)):
                for t in range(1,10):
                    result,_=gate_choice(mode,hand,t,past((5,6,8)),8)
                    self.assertIn(result,hand)
    def test_all_three_standard_round_limits_and_shuffling(self):
        for n in (4,5,6):
            hands=deal(n,Random(20409300000+n*10000))
            self.assertEqual(tuple(map(len,hands)),
                             (8,8,7,7) if n==4 else (30//n,)*n)
            outcome,hist=play(hands,lowest,trace=True,cards_per_turn=1)
            self.assertLessEqual(len(hist),{4:7,5:6,6:5}[n])
            self.assertEqual(PHASE[n],{4:6,5:4,6:3}[n])
            self.assertEqual(BLOCKS[n][1]-BLOCKS[n][0],1000)
    def test_duplicate_rank_not_certified_by_single_prior_copy(self):
        h=(5,8)
        one=((1,((0,5),(1,8)),1),)
        for mode in ("double_cert_current","double_cert_gap","gap_cert_any_future"):
            self.assertEqual(gate_choice(mode,h,5,one,8)[0],8)


if __name__=="__main__":
    unittest.main()
