"""Independent checks for the distributional fifth-responder experiment."""
import unittest
from random import Random

from fifth_gain_atlas import band, summarize
from game import deal, play
from five_exact import five_champion
from fifth_five import fifth_seat, fifth_scores, FifthFive
from fourth_five import FourthFive


class FifthGainAtlasTests(unittest.TestCase):
    def test_strata_disjoint_and_complete(self):
        self.assertEqual([band(t) for t in range(1,11)],
            ["early_1_4"]*4+["middle_5_7"]*3+["late_8_10"]*3)

    def test_summary_is_unbiased_sample_variance(self):
        a,b=summarize([0.,1.])
        self.assertEqual(a,.5)
        self.assertAlmostEqual(b, .98)

    def test_known_positive_state_is_reachable_without_peeking(self):
        seed=102500076
        hands=deal(5,Random(seed))
        _,hist=play(hands,five_champion(),trace=True,cards_per_turn=1)
        opening=hist[:4]
        target=opening[-1][2]
        self.assertEqual(target,6)
        seat=fifth_seat(target)
        own=list(hands[seat])
        for _,moves,_ in opening:
            for p,v in moves:
                if p==seat:
                    own.remove(v)
        self.assertEqual(tuple(sorted(own)),(6,8))
        # Only public transcript and the nominated player's private pair
        # enter either action function or its exact posterior calculation.
        former=FourthFive()(tuple(own),target,opening,seat,Random(0))
        selected=FifthFive()(tuple(own),target,opening,seat,Random(0))
        s0,s1,total=fifth_scores(tuple(own),target,opening,seat)
        self.assertEqual((former,selected),(6,8))
        scores={own[0]:s0,own[1]:s1}
        self.assertEqual((scores[selected]-scores[former],total),(12,72))


if __name__=="__main__":
    unittest.main()
