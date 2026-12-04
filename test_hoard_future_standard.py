"""Skeptical equivalence and legal-information tests for future-card hoarding."""
import unittest
from random import Random

from game import deal,play
from public_inference import PublicInference
from hoard_future_standard import HoardFuture
from final_round_reservation import independent_replay


class HoardFutureTests(unittest.TestCase):
    def test_gap_nine_exactly_reproduces_inference_priority(self):
        for n in (4,5,6):
            for target in range(1,11):
                for r in range(0,5):
                    for p in range(n):
                        counts=[r]*n
                        absent=[set() for _ in range(n)]
                        base=PublicInference(n,"cycle","owner_certificate",3)
                        modified=HoardFuture(n,"cycle","owner_certificate",3,9)
                        self.assertEqual(base.rank(p,target,r,absent,counts),
                                         modified.rank(p,target,r,absent,counts))

    def test_hypothesis_changes_actual_order(self):
        n=5
        kw=(0,3,0,[set() for _ in range(n)],[0]*n)
        b=PublicInference(n,"cycle","owner_certificate",3)
        h=HoardFuture(n,"cycle","owner_certificate",3,0)
        self.assertLess(b.rank(*kw).index(6),b.rank(*kw).index(1))
        self.assertLess(h.rank(*kw).index(1),h.rank(*kw).index(6))

    def test_legal_cards_public_replay_all_priority_player_counts(self):
        for n in (4,5,6):
            for gap in (0,2,9):
                strategy=HoardFuture(n,"cycle","owner_certificate",3,gap)
                for seed in (103199996,103199997):
                    hands=deal(n,Random(seed))
                    won,hist=play(hands,strategy,
                        Random(seed+10000000),trace=True,cards_per_turn=1)
                    self.assertEqual(independent_replay(hands,hist)>10,won)
                    for _,moves,_ in hist:
                        self.assertEqual(len(moves),len(set(p for p,_ in moves)))


if __name__=="__main__":
    unittest.main()
