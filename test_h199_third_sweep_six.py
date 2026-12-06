"""Independent source-engine and legal Bayesian SIX triple-sweep skepticism."""
import unittest
from collections import Counter
from random import Random

from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from game import deal, play
from h196_bidirectional_six import H196BidirectionalSix
from h199_third_sweep_six import H199ThirdSweepSix, paired_p
from standard_champions import pre_h191_standard


class H199Tests(unittest.TestCase):
    def test_guard_and_exact_pairing(self):
        with self.assertRaises(ValueError):
            H199ThirdSweepSix(2000)
        self.assertEqual(paired_p(0, 0), 1)
        self.assertEqual(paired_p(0, 5), 0.0625)
        self.assertEqual(paired_p(4, 4), 1)

    def test_original_engines_all_primary_counts(self):
        for n in (4, 5, 6):
            for seed in (19900 + n, 19910 + n):
                hands = deal(n, Random(seed))
                self.assertEqual(tuple(map(len, hands)),
                                 (8, 8, 7, 7) if n == 4 else (30 // n,) * n)
                self.assertEqual(Counter(v for hand in hands for v in hand),
                                 Counter({v: 3 for v in range(1, 11)}))
                won, history = play(hands, lambda h,t,hi,p,r: min(h),
                                    trace=True, cards_per_turn=1)
                self.assertEqual(independent_replay(hands, history) > 10, won)
                for roundno, (_, moves, _) in enumerate(history):
                    self.assertEqual(tuple(p for p,_ in moves),
                                     tuple(p for p,h in enumerate(hands)
                                           if len(h) > roundno))

    def test_triple_sweep_monotone_on_live_public_histories(self):
        observed = 0
        for seed in (1070600000,1070600001,1070600002,1070600003,
                     1071600000,1071600001):
            hands = deal(6, Random(seed))
            traces = {}
            for name, strategy in (("h126", lambda: pre_h191_standard(6)),
                                   ("h196", H196BidirectionalSix),
                                   ("h199", H199ThirdSweepSix)):
                won,history = play(hands,strategy(),Random(seed + 10000000),
                                   trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(hands,history)>10,won)
                traces[name] = history
            self.assertEqual(traces["h126"][:3],traces["h196"][:3])
            self.assertEqual(traces["h126"][:3],traces["h199"][:3])
            if len(traces["h126"]) <= 3:
                continue
            public = tuple(traces["h126"][:3])
            _,m2,s2 = exact_public_team_plan_six(
                public,10000,2,"best","h116","initial","portfolio")
            _,m3,s3 = exact_public_team_plan_six(
                public,10000,3,"best","h116","initial","portfolio")
            self.assertEqual(m2,m3)
            self.assertLessEqual(s2[2],s3[2])
            observed += bool(m3)
        self.assertGreater(observed,0)


if __name__=="__main__":
    unittest.main()
