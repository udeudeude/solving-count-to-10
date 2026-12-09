"""Independent skeptical tests for H305 original STANDARD and first-change theorem."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h223_certified_veto_standard import certified_doomed
from h305_early_certified_veto import (
    SIZES, CUT, MODES, H305EarlyCertifiedVeto,
    active_count, chosen_alternative, independent_first_divergence,
    binomial_p, incumbent)


class H305Skeptical(unittest.TestCase):
    def test_public_capacity_certificate_and_two_legal_alternatives(self):
        # Two tens have already been publicly spent; no complete 1..10
        # chain fits into the current four-actor simultaneous round.
        history=((1,((0,10),(1,10)),1),)
        for mode in MODES:
            move=chosen_alternative((3,10),1,history,10,4,mode)
            self.assertEqual(move,3)
            self.assertIsNotNone(certified_doomed(
                (3,10),1,history,10,4))
        self.assertEqual(chosen_alternative((3,10),1,(),10,4,"obsolete"),10)

    def test_private_predecessor_monopoly_certificate(self):
        # Target 5, last seven, but acting seat alone holds both unplayed sixes.
        history=((5,((0,7),(1,7),(2,6)),5),)
        self.assertEqual(certified_doomed((6,6,7),5,history,7,6)[0],"monopoly")
        self.assertEqual(chosen_alternative((6,6,7),5,history,7,6,"frontier"),6)

    def test_modes_differ_without_consulting_other_hands(self):
        history=((5,((1,10),(2,10)),5),)
        # Here y=10 is too distant for 4 active seats; both 1 and 5 exist.
        self.assertEqual(chosen_alternative((1,5,10),5,history,10,4,"obsolete"),1)
        self.assertEqual(chosen_alternative((1,5,10),5,history,10,4,"frontier"),5)
        self.assertEqual(binomial_p(5,0),0.0625)
        self.assertEqual(binomial_p(0,0),1.)

    def test_one_card_deck_shapes_and_original_replay(self):
        for players in (4,5,6):
            for k in range(5):
                cards=deal(players,Random(3050000+100*players+k))
                self.assertEqual(tuple(map(len,cards)), SIZES[players])
                self.assertEqual(Counter(v for h in cards for v in h),
                                 Counter({v:3 for v in range(1,11)}))
                self.assertEqual(active_count(players,()),players)
                self.assertEqual(active_count(players,((1,(),1),)*CUT[players]),
                                 {4:4,5:5,6:6}[players])
                old, hist=play(cards, incumbent(players),
                               Random(13050000+k), trace=True, cards_per_turn=1)
                self.assertEqual((independent_replay(cards,hist)>10),old)
                for mode in MODES:
                    new, new_hist=play(cards,H305EarlyCertifiedVeto(players,mode),
                                      Random(13050000+k), trace=True,
                                      cards_per_turn=1)
                    self.assertEqual((independent_replay(cards,new_hist)>10),new)
                    diff=independent_first_divergence(cards,hist,new_hist,players)
                    self.assertFalse(old and diff)
                    self.assertFalse(old and not new)
                    for r,(_,moves,_) in enumerate(new_hist):
                        self.assertEqual(tuple(s for s,_v in moves),
                                         tuple(s for s,sz in enumerate(SIZES[players])
                                               if sz>r))

    def test_early_certificate_never_changes_uncertified_choice(self):
        self.assertEqual(chosen_alternative((3,4,10),1,(),10,6,"obsolete"),10)
        with self.assertRaises(ValueError):
            H305EarlyCertifiedVeto(3,"obsolete")
        with self.assertRaises(ValueError):
            H305EarlyCertifiedVeto(6,"unknown")


if __name__=="__main__":
    unittest.main()
