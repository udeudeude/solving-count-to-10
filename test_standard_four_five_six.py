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
                    expected_seats = tuple(range(players))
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
                    self.assertEqual(len(history),min(len(h) for h in hands))
                    left = tuple(sum(c.values()) for c in original)
                    self.assertEqual(left, (1,1,0,0) if players == 4
                                     else (0,)*players)
    def test_four_player_seven_full_rounds_only_and_two_unplayed_cards(self):
        # A deterministic physical deal on which the invented eighth round
        # changes a loss into a win under the lowest-card reference policy.
        hands=deal(4,Random(9))
        won,history=play(hands,lowest,cards_per_turn=1,trace=True)
        self.assertFalse(won)
        self.assertEqual(len(history),7)
        self.assertTrue(all(tuple(seat for seat,_ in moves)==(0,1,2,3)
                            for _,moves,_ in history))
        remaining=[list(hand) for hand in hands]
        for _,moves,_ in history:
            for seat,value in moves:
                remaining[seat].remove(value)
        self.assertEqual(tuple(map(len,remaining)),(1,1,0,0))
        self.assertEqual(sorted(v for hand in remaining for v in hand),[7,10])
        self.assertEqual(history[-1][2],10)
    def test_two_card_policy_is_invalid_in_standard(self):
        for players in (4,5,6):
            hands=deal(players,Random(players))
            with self.assertRaises(ValueError):
                play(hands,lambda hand,target,history,player,rng: (hand[0],hand[-1]),
                     cards_per_turn=1)


if __name__=="__main__":
    unittest.main()
