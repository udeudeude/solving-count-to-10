"""Independent H394 private-shadow original winner preservation tests."""
import unittest
from random import Random
from game import deal,play
from h262_public_ten_mutex import H262CoherentFour
from h394_shadow_incumbent_four import H394ShadowFour,STARTS,GAMES,cohort,compare
class ShadowIncumbentTests(unittest.TestCase):
    def test_frozen_seeds_and_intact_frozen_control(self):
        self.assertEqual(STARTS,(20403200000,20403210000))
        self.assertEqual(GAMES,500)
        with self.assertRaises(ValueError):
            cohort(20402600000,2,2)  # H388 untouched championship block forbidden
        self.assertEqual(compare([1,1,0,0],[1,0,0,1])["rescues"],1)
    def test_real_original_four_safety_on_fixed_deals(self):
        for k in range(20):
            seed=20403200000+k
            deal_cards=deal(4,Random(seed))
            old,h0=play(deal_cards,H262CoherentFour(),Random(seed+10000000),
                        cards_per_turn=1,trace=True)
            new,h1=play(deal_cards,H394ShadowFour(),Random(seed+10000000),
                        cards_per_turn=1,trace=True)
            if old:
                self.assertTrue(new)
                self.assertEqual(h0,h1)
            self.assertEqual(h0[:min(len(h0),5)],h1[:min(len(h1),5)])
    def test_source_tiny_deal_replay(self):
        r=cohort(STARTS[0],2,2)
        self.assertEqual(r["games"],2)
        self.assertEqual(r["policies"]["H394_shadow"]["paired_vs_H262"]["regressions"],0)
if __name__=="__main__":
    unittest.main()
