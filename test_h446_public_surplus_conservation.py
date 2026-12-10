"""H446 independent tests on genuine original 4/5/6 physical histories."""
import unittest
from collections import Counter
from random import Random
from game import deal,play,lowest
from h446_public_surplus_conservation import verify_conservation

class ConservationTests(unittest.TestCase):
    def test_legal_unequal_four_and_equal_five_six(self):
        for players,k in ((4,5),(5,4),(6,3)):
            for seed in range(100):
                hands=deal(players,Random(20000000+players*1000+seed))
                won,hist=play(hands,lowest,trace=True,cards_per_turn=1)
                if len(hist)<k:
                    self.assertTrue(won)
                    continue
                public=hist[:k]
                x=verify_conservation(players,public)
                remaining=[list(hand) for hand in hands]
                for _before,moves,_after in public:
                    for seat,value in moves:
                        remaining[seat].remove(value)
                self.assertEqual(sum(map(len,remaining)),x["unplayed"])
                self.assertEqual(sum(v<public[-1][2] for h in remaining for v in h),
                                 x["obsolete"])
                self.assertEqual(x["surplus"],
                    sum(max(0,n-1) for v,n in Counter(v for h in remaining
                               for v in h).items() if v>=public[-1][2]))
                if x["extinct"]==0:
                    self.assertTrue(x["no_extinct_identity"])
            if players==4:
                self.assertEqual(30-4*k,10)

    def test_invalid_public_rows(self):
        with self.assertRaises(ValueError):
            verify_conservation(4,[(1,((0,1),(0,2),(2,3),(3,4)),2)])
        with self.assertRaises(ValueError):
            verify_conservation(3,[(1,((0,1),(1,2),(2,3)),2)])

if __name__=="__main__":
    unittest.main()
