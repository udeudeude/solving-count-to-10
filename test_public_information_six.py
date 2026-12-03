"""External six-player public-information diagnostic safeguards."""
from collections import Counter
import unittest
from random import Random
from evolved_codebook import BookSix, forward
from exact_belief import ExactPublicPosterior, prior_play_compatible
from game import deal, play
from public_information_six import (
    remaining_after_three, per_deal_information, cohort
)


class PublicInformationSixTests(unittest.TestCase):
    def test_private_support_and_six_active_one_card_rounds(self):
        for seed in range(85600000,85600016):
            hands=deal(6,Random(seed))
            for policy in (BookSix(),forward()):
                won,hist=play(hands,policy,trace=True,cards_per_turn=1)
                if len(hist)<3:
                    continue
                for _,moves,_ in hist[:3]:
                    self.assertEqual(len(moves),6)
                    self.assertEqual(len(set(p for p,v in moves)),6)
                left=remaining_after_three(hands,hist[:3])
                for me in range(6):
                    post=ExactPublicPosterior(policy,tuple(left[me]),hist[:3],me)
                    self.assertLessEqual(post.total,113400)
                    self.assertGreater(post.total,0)
                    for i,p in enumerate(post.others):
                        self.assertIn(tuple(sorted(left[p])),post.options[i])
                        self.assertTrue(prior_play_compatible(
                            policy,tuple(sorted(left[p])),hist[:3],p))

    def test_bits_are_deterministic_with_same_public_and_private_info(self):
        for seed in range(85600100,85600108):
            hands=deal(6,Random(seed))
            for policy in (BookSix(),forward()):
                a=per_deal_information(hands,policy)
                b=per_deal_information(hands,policy)
                self.assertEqual(a,b)
                if a is not None:
                    self.assertGreaterEqual(a,0.0)

    def test_small_paired_experiment(self):
        result=cohort(85200000,16)
        self.assertEqual(len(result["book"]),len(result["forward"]))
        self.assertEqual(len(result["difference"]),len(result["forward"]))
        for a,b,d in zip(result["forward"],result["book"],
                         result["difference"]):
            self.assertAlmostEqual(b-a,d)


if __name__ == "__main__":
    unittest.main()
