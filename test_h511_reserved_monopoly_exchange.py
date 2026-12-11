"""H511 skeptical standard-rule, pure-certificate, reservation and audit tests."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from h511_reserved_monopoly_exchange import (
    BLOCKS, MODES, PHASE, LIMIT, certifiable, earliest_public_extinction,
    ReservedMonopoly, independent_scorer, trial, exact_p)


class H511Tests(unittest.TestCase):
    def test_physical_30_card_4_5_6_rules(self):
        for n in (4,5,6):
            hands=deal(n,Random(511000+n))
            self.assertEqual([len(h) for h in hands],
                             [8,8,7,7] if n==4 else [30//n]*n)
            self.assertEqual(Counter(x for h in hands for x in h),
                             Counter({r:3 for r in range(1,11)}))
            from game import lowest
            won,hist=play(hands,lowest,Random(1),trace=True)
            self.assertEqual(won,independent_scorer(hands,hist,n))
            self.assertLessEqual(len(hist),LIMIT[n])
            self.assertTrue(won or len(hist)==LIMIT[n])
            if n==4 and not won:
                self.assertEqual(len(hist),7)

    def test_certificate_uses_only_public_and_own(self):
        for n in (4,5,6):
            for owned in (1,2,3):
                public=3-owned
                history=tuple((1,tuple((j,n if False else 7) for j in range(public)),1)
                              for _ in range(1))
                hand=tuple([7]*owned+[1,9])
                proof=certifiable(hand,7,history,1,"reserve_obsolete",n)
                self.assertEqual(proof["owned"],owned)
                self.assertEqual(proof["public"],public)
                self.assertEqual(proof["reservation"],1)
                self.assertIsNone(certifiable(hand,7,history,9,
                                               "reserve_obsolete",n))
                self.assertIsNotNone(certifiable(hand,7,history,9,
                                                  "reserve_future",n))
                if owned<3:
                    self.assertIsNone(certifiable(hand,7,(),1,
                                                  "reserve_any",n))
                self.assertIsNone(certifiable((7,),7,history,1,
                                               "reserve_any",n))
            self.assertIsNone(certifiable((7,2,9),7,(),2,
                                          "reserve_any",n))
        # FOUR's seventh round is terminal despite two extra dealt cards.
        seven=tuple((1,((0,7),),1) for _ in range(6))
        self.assertIsNone(certifiable((7,1),7,seven,1,
                                      "reserve_any",4))

    def test_reservation_synchronizes_own_next_row(self):
        pol=ReservedMonopoly(5,"reserve_future")
        pol.champion=lambda hand,t,h,s,r: 9
        # two publicly played 7s and one privately held 7.
        history=((1,((0,7),(1,7)),1),)
        c=pol((7,9,3),7,history,2,Random(2))
        self.assertEqual(c,7)
        self.assertEqual(pol.reservations[2],9)
        c2=pol((9,3),8,history+((7,((2,7),),8),),2,Random(2))
        self.assertEqual(c2,9)
        self.assertFalse(pol.reservations)
        self.assertEqual(pol.reservations_honored[2],1)
        self.assertEqual(pol((3,),9,history,2,Random(2)),3)

    def test_irreversible_public_death_never_mistaken_for_win(self):
        self.assertIsNone(earliest_public_extinction(()))
        x=((1,((0,4),(1,4),(2,4)),1),)
        self.assertEqual(earliest_public_extinction(x)["rank"],4)
        y=((1,((0,1),(1,2),(2,3),(3,4)),5),)
        self.assertIsNone(earliest_public_extinction(y))
        # A rank consumed AFTER being counted is no longer fatal.
        z=y+((5,((0,1),(1,1),(2,1),(3,9)),5),)
        self.assertIsNone(earliest_public_extinction(z))

    def test_paired_significance(self):
        self.assertEqual(exact_p(0,8),1/128)
        self.assertEqual(exact_p(1,1),1.)
        self.assertEqual(len(set(s for block in BLOCKS.values() for s in block)),6)
        with self.assertRaises(ValueError):
            ReservedMonopoly(3,"reserve_any")
        with self.assertRaises(ValueError):
            certifiable((7,3),7,(),3,"reserve_any",3)
        with self.assertRaises(ValueError):
            trial(5,123,2)

    def test_complete_original_smoke(self):
        for n in (4,5,6):
            result=trial(n,BLOCKS[n][0],2)
            self.assertEqual(result["games"],2)
            for mode in MODES:
                self.assertEqual(sum(bytes.fromhex(result["flags_hex"][mode])),
                                 result["wins"][mode])
                self.assertLessEqual(result["extinction"][mode].get("dead",0),
                                     2-result["wins"][mode])


if __name__=="__main__":
    unittest.main()
