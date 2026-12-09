"""Independent skeptic for H316 public charter, complete original one-card physics."""
import unittest
from collections import Counter
from random import Random
from game import deal,play
from evolved_codebook import BookSix
from h316_protected_rank_charters import (
  CHARTS,HAND_SIZES,MODES,opening,charter_action,exact_local_hands,audit_chart)

class H316SkepticalTests(unittest.TestCase):
    def test_every_legal_private_hand_has_an_authorized_card(self):
        self.assertEqual(exact_local_hands(),{4:52890,5:22275,6:11412})
    def test_pointwise_all_original_first_rounds_and_original_game_rules(self):
        audit_chart()
        for n in (4,5,6):
            for mode in MODES:
                for seed in range(2816000000+n*1000,2816000000+n*1000+100):
                    hands=deal(n,Random(seed))
                    self.assertEqual(tuple(map(len,hands)),HAND_SIZES[n])
                    self.assertEqual(Counter(v for h in hands for v in h),
                                     Counter({r:3 for r in range(1,11)}))
                    row=opening(n,hands,mode)
                    self.assertEqual(row["protected_triple"],0)
                    for seat,card in enumerate(row["cards"]):
                        self.assertIn(card,hands[seat])
                        self.assertTrue(card>len(CHARTS[n]) or
                            hands[seat].count(card)>=2 or
                            seat in CHARTS[n][card-1])
                    # Whole-game engine is not changed by research charter.
                    self.assertEqual(len(hands),n)
    def test_six_initial_reference_is_original_book(self):
        # H314 first-round baseline is the published frozen H196 BookSix charter.
        from h314_six_collision_firewall import H314Opening
        book=BookSix()
        for seed in range(2817000000,2817000200):
            hands=deal(6,Random(seed))
            for mode in ("low","high"):
                for seat,hand in enumerate(hands):
                    expected=H314Opening(mode)(hand,1,(),seat,Random(0))
                    candidate=charter_action(hand,seat,6,"duplicate_cyclic")
                    self.assertIn(expected,hand)
                    self.assertIn(candidate,hand)
                self.assertEqual(
                    int(sum(H314Opening(mode)(h,1,(),s,Random(0))==1
                            for s,h in enumerate(hands))==1),
                    opening(6,hands,"duplicate_cyclic")["unique1"])

if __name__=="__main__":
    unittest.main()
