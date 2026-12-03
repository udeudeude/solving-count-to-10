"""Legality, soundness, and backward-compatibility checks for book rerouting."""
import unittest
from random import Random
from game import deal, play
from evolved_codebook import BookSix, BOOK
from book_absence import AdaptiveBookSix, VARIANTS, cohort, audit_absences
from final_round_reservation import independent_replay


class TestBookAbsence(unittest.TestCase):
    def test_public_noop_exactly_matches_learned_champion(self):
        result = cohort(82699000, 150,
                        {"book": BookSix(),
                         "noop": AdaptiveBookSix("none")},
                        audit=40)
        self.assertEqual(result["book"], result["noop"])

    def test_modes_legal_immutable_and_one_card(self):
        for name, policy in VARIANTS.items():
            for seed in range(50, 80):
                hands = deal(6, Random(seed))
                original = tuple(tuple(h) for h in hands)
                won, history = play(hands, policy, trace=True, cards_per_turn=1)
                self.assertEqual(original, tuple(tuple(h) for h in hands))
                self.assertEqual(independent_replay(hands, history) > 10, won)
                self.assertTrue(all(len(moves) == 6 for _, moves, _ in history))
                audit_absences(hands, policy, history)

    def test_obsolete_reveal_proves_no_future_owned_cards(self):
        # At round 0 a player assigned value 1 might not hold it, but
        # target is one so nothing can be obsolete. A fabricated *prior*
        # obsolete choice at round 1 is enough to exercise the induction.
        # A legal arithmetic transcript: round one counts 1 and 2,
        # then two copies of 3 collide. Next round seat 1 plays
        # obsolete 1, so it cannot hold its then-owned future value 7.
        prev = ((1, ((0,1),(1,2),(2,3),(3,3),(4,5),(5,6)), 3),
                (3, ((0,2),(1,1),(2,4),(3,4),(4,5),(5,6)), 3))
        for policy in (AdaptiveBookSix("all",1),
                       AdaptiveBookSix("all",-1),
                       AdaptiveBookSix("target",1)):
            absent = policy.public_absences(prev)
            self.assertIn(7, absent[1])
            self.assertEqual(BOOK[1][6], 1)
            self.assertEqual(len(absent), 6)

    def test_certificate_outranks_reassignment(self):
        for policy in VARIANTS.values():
            self.assertEqual(policy((1,1,1,7,10),1,(),5,Random(1)),1)

if __name__=="__main__":
    unittest.main()
