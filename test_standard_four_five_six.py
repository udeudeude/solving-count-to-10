"""Independent STANDARD one-card engine invariants for the primary 4/5/6 counts.

This deliberately avoids the research strategy implementation so a policy
refactor cannot accidentally change the foundational game semantics.
"""
import unittest
from collections import Counter
from random import Random

from game import deal, play, lowest, highest


class StandardFourFiveSixTests(unittest.TestCase):
    def test_all_unequal_and_equal_deal_sizes_and_physical_deck(self):
        for players in (4, 5, 6):
            expected = [8, 8, 7, 7] if players == 4 else [30 // players] * players
            for seed in range(60):
                hands = deal(players, Random(520000000 + players*1000 + seed))
                self.assertEqual(list(map(len, hands)), expected)
                self.assertEqual(
                    Counter(x for h in hands for x in h),
                    Counter({v: 3 for v in range(1, 11)}))
    def test_every_revealed_card_is_physical_attributed_and_simultaneous(self):
        for players in (4, 5, 6):
            for seed in range(80):
                hands = deal(players, Random(520000000+players*1000+seed))
                original = [Counter(h) for h in hands]
                saved = tuple(tuple(h) for h in hands)
                won, history = play(hands, lowest, Random(seed+10000000),
                                    cards_per_turn=1, trace=True)
                self.assertEqual(tuple(tuple(h) for h in hands),saved)
                count = 1
                for round_index, (before, moves, after) in enumerate(history):
                    self.assertEqual(before,count)
                    expected_seats = tuple(
                        seat for seat,hand in enumerate(hands)
                        if len(hand)>round_index)
                    self.assertEqual(tuple(seat for seat,_ in moves),expected_seats)
                    self.assertEqual(len(moves),len(expected_seats))
                    values = Counter(value for _,value in moves)
                    for seat,value in moves:
                        self.assertGreater(original[seat][value],0)
                        original[seat][value]-=1
                    singleton={v for v,c in values.items() if c==1}
                    while count in singleton:
                        count+=1
                    self.assertEqual(after,count)
                self.assertEqual(won,count>10)
                if not won:
                    self.assertEqual(len(history),max(len(h) for h in hands))
                    self.assertTrue(all(not any(qty > 0 for qty in c.values())
                                        for c in original))
    def test_four_player_short_hands_go_inactive_without_redeal(self):
        # Highest-first is a useful high-stall control; choose a verified
        # nonwinning physical deal instead of assuming one seed is a loss.
        for seed in range(60):
            hands=deal(4,Random(521400000+seed))
            won,history=play(hands,highest,cards_per_turn=1,trace=True)
            if not won:
                self.assertEqual(len(history),8)
                self.assertEqual(tuple(p for p,_ in history[6][1]),(0,1,2,3))
                self.assertEqual(tuple(p for p,_ in history[7][1]),(0,1))
                return
        self.fail("no suitable nonwinning four-player sample")
    def test_two_card_policy_is_invalid_in_standard(self):
        for players in (4,5,6):
            hands=deal(players,Random(players))
            with self.assertRaises(ValueError):
                play(hands,lambda hand,target,history,player,rng: (hand[0],hand[-1]),
                     cards_per_turn=1)


if __name__=="__main__":
    unittest.main()
