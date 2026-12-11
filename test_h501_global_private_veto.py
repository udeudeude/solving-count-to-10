"""H501 global private-monopoly veto skeptical checks."""
import unittest
from h501_global_private_veto import certified_veto, BLOCKS, MODES
from game import deal, play, lowest
from random import Random


def history(*ranks):
    return tuple((1,((0,r),),1) for r in ranks)


class GlobalVetoTests(unittest.TestCase):
    def test_global_certified_gap_veto_even_at_target_one(self):
        h=(3,7)
        prev=history(3,7,3,7)
        for mode in MODES[1:]:
            card,proof=certified_veto(mode,h,1,prev,7)
            self.assertEqual(card,3)
            self.assertEqual(proof["blocker"],3)
    def test_unconfirmed_private_rank_is_not_certificate(self):
        h=(3,7)
        for mode in MODES[1:]:
            self.assertEqual(certified_veto(mode,h,1,history(3,7,7),7)[0],7)
            self.assertEqual(certified_veto(mode,h,1,history(3,3,7),7)[0],7)
    def test_multiple_certified_gaps_choose_according_to_precommitment(self):
        h=(2,4,7,1)
        prev=history(2,4,7,2,4,7)
        self.assertEqual(certified_veto("earliest_prerequisite",h,2,prev,7)[0],2)
        self.assertEqual(certified_veto("latest_prerequisite",h,2,prev,7)[0],4)
        self.assertEqual(certified_veto("defer_if_obsolete",h,2,prev,7)[0],1)
    def test_four_five_six_physical_engine(self):
        for n in (4,5,6):
            hands=deal(n,Random(20409400000+n*10000))
            self.assertEqual(tuple(map(len,hands)),
                (8,8,7,7) if n==4 else (30//n,)*n)
            won,hist=play(hands,lowest,trace=True,cards_per_turn=1)
            self.assertLessEqual(len(hist),{4:7,5:6,6:5}[n])
            self.assertEqual(BLOCKS[n][1]-BLOCKS[n][0],1000)


if __name__=="__main__":
    unittest.main()
