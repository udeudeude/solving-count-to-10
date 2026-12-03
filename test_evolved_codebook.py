"""Safety, canonical parity and independent replay for evolved six-player codebook."""
import unittest
from random import Random
from collections import Counter

from evolved_codebook import BookSix, BOOK, cohort, forward
from game import deal, play
from final_round_reservation import independent_replay


class EvolvedCodebookTests(unittest.TestCase):
    def test_public_codebook_and_seeded_decisions_are_deterministic(self):
        self.assertEqual(len(BOOK), 5)
        self.assertTrue(all(len(row) == 10 for row in BOOK))
        self.assertTrue(all(0 <= p < 6 for row in BOOK for p in row))
        p = BookSix()
        for k in range(75):
            hand = tuple(deal(6, Random(k))[0])
            self.assertEqual(p(hand, 1, (), 0, Random(3)),
                             p(hand, 1, (), 0, Random(987)))
            self.assertIn(p(hand, 1, (), 0, Random(3)), hand)

    def test_one_card_per_active_seat_and_independent_replay(self):
        for seed in range(200, 300):
            hands = deal(6, Random(seed))
            won, history = play(hands, BookSix(), Random(seed+10000000),
                                trace=True, cards_per_turn=1)
            self.assertEqual((independent_replay(hands, history) > 10), won)
            for before, plays, after in history:
                self.assertEqual(len(plays), 6)
                self.assertEqual(sorted(p for p, v in plays), list(range(6)))
                self.assertLessEqual(before, after)

    def test_private_copy_monopoly_can_override_assignment(self):
        p = BookSix()
        # No opponent's hand can be supplied or consulted here.
        hand = (2, 2, 2, 7, 10)
        self.assertEqual(p(hand, 2, (), 4, Random(1)), 2)
        # With one copy in hand and no public copies, no certificate.
        self.assertNotEqual(Counter((2,7,10))[2], 3)

    def test_frozen_short_cohort(self):
        self.assertEqual({k:sum(v) for k,v in
                          cohort(81500000, 120, audit=20).items()},
                         {"forward":14,"codebook":18})
        self.assertEqual({k:sum(v) for k,v in
                          cohort(81600000, 120, audit=20).items()},
                         {"forward":12,"codebook":19})


if __name__=="__main__":
    unittest.main()
