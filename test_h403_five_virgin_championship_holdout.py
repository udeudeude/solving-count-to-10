"""H403 prior-source skeptical tests. NEVER draw or inspect new H403 seeds."""
import unittest
from h403_five_virgin_championship_holdout import STARTS,GAMES,cohort
from h400_five_two_protocol_replication import STARTS as DEV_STARTS
from h396_five_early_window import STARTS as OLD_STARTS
from h398_five_shadow_insurance import STARTS as SHADOW_STARTS

class H403Tests(unittest.TestCase):
    def test_six_thousand_virgin_five_deals_without_any_overlap(self):
        self.assertEqual(STARTS,(20404400000,20404460000))
        self.assertEqual(GAMES,3000)
        samples=[(s,GAMES) for s in STARTS]
        samples.extend((s,1500) for s in DEV_STARTS)
        samples.extend((s,300) for s in OLD_STARTS+SHADOW_STARTS)
        for i,(a,n) in enumerate(samples):
            for b,m in samples[i+1:]:
                self.assertTrue(a+n<=b or b+m<=a,(a,n,b,m))
        with self.assertRaises(ValueError):cohort(20404000000,2,0)
        with self.assertRaises(ValueError):cohort(STARTS[0],GAMES+1,0)

    def test_registry_is_still_incumbent_five(self):
        from standard_champions import champion_standard,pre_h408_five
        from h216_five_portfolio import H216FivePortfolio
        from h398_five_shadow_insurance import H398ShadowFive
        self.assertIsInstance(pre_h408_five(),H216FivePortfolio)
        self.assertIsInstance(champion_standard(5),H398ShadowFive)

    def test_one_card_engine_primary_count_invariants(self):
        from game import deal
        from random import Random
        from collections import Counter
        for players in (4,5,6):
            original=deal(players,Random(20404090000+players))
            expected=(8,8,7,7) if players==4 else ((6,)*5 if players==5 else (5,)*6)
            self.assertEqual(tuple(map(len,original)),expected)
            self.assertEqual(Counter(v for h in original for v in h),
                             Counter({v:3 for v in range(1,11)}))

if __name__=="__main__":unittest.main()
