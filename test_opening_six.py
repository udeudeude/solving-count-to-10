"""Independent four-exception opening policy boundary and engine checks."""
import unittest
from random import Random
from game import deal, play
from evolved_codebook import BookSix, forward
from opening_six import OpeningSix, FIRST_ROUND_EXCEPTIONS, cohort, paired
from final_round_reservation import independent_replay


class OpeningSixTests(unittest.TestCase):
    def test_only_four_round_one_reassignments(self):
        self.assertEqual(FIRST_ROUND_EXCEPTIONS, {4:5,6:4,7:5,8:5})
        from evolved_codebook import BOOK
        self.assertEqual(BOOK[0],tuple(FIRST_ROUND_EXCEPTIONS.get(v,(v-1)%6)
                                       for v in range(1,11)))

    def test_first_round_matches_full_book_and_later_forward(self):
        policy=OpeningSix()
        book=BookSix()
        simple=forward()
        for seed in range(900,1000):
            hand=tuple(deal(6,Random(seed))[0])
            self.assertEqual(policy(hand,1,(),0,Random(1)),
                             book(hand,1,(),0,Random(3)))
            public=((1,tuple((p,p+1) for p in range(6)),1),)
            self.assertEqual(policy(hand,1,public,0,Random(2)),
                             simple(hand,1,public,0,Random(3)))

    def test_complete_legal_one_card_replay(self):
        for seed in range(1200,1400):
            hands=deal(6,Random(seed))
            won, history=play(hands,OpeningSix(),trace=True,cards_per_turn=1)
            self.assertEqual((independent_replay(hands,history)>10),won)
            self.assertTrue(all(len(moves)==6 for _,moves,_ in history))

    def test_frozen_smoke_parity(self):
        out=cohort(82400000,120,audit=40)
        self.assertEqual({k:sum(v) for k,v in out.items()},
                         {"forward":13,"opening_four_exceptions":18,
                          "full_book":18})


if __name__=="__main__":
    unittest.main()
