"""Independent skeptical checks for the corrected seven-round FOUR rule.

The historical eighth round is not part of Hunter's Count to 10.
"""
import unittest
from random import Random

from game import deal, play, lowest, highest
from h128_four_true_prior import winner, advance
from h134_prefix_ceiling_standard import omniscient_two_rounds
from final_round_reservation import independent_replay


class CorrectedFourRoundTests(unittest.TestCase):
    def test_no_eighth_round_on_deterministic_false_win(self):
        physical = deal(4, Random(9))
        won, transcript = play(physical, lowest, Random(10009),
                               cards_per_turn=1, trace=True)
        self.assertFalse(won)
        self.assertEqual(len(transcript), 7)
        self.assertEqual(independent_replay(physical, transcript), 10)
        remaining = [list(hand) for hand in physical]
        for _, moves, _ in transcript:
            self.assertEqual(tuple(seat for seat, _ in moves), (0, 1, 2, 3))
            for seat, card in moves:
                remaining[seat].remove(card)
        self.assertEqual(tuple(map(len, remaining)), (1, 1, 0, 0))
        self.assertEqual(sorted(card for hand in remaining for card in hand),
                         [7, 10])
        # The obsolete engine would then play those two cards and count 10.
        self.assertEqual(advance(10, (7, 10)), 11)

    def test_terminal_payoff_does_not_count_eighth_round(self):
        # Seat zero must play its 9 now and leaves its 10 forever unused.
        self.assertEqual(winner(9, (9, 10), (2, 2), (3,), (4,), 9, 2), 0)
        self.assertEqual(advance(10, (10, 2)), 11)  # Former false victory.
        self.assertEqual(winner(9, (9, 2), (10, 5), (3,), (4,), 9, 10), 1)

    def test_offline_four_oracle_stops_after_seventh(self):
        self.assertFalse(omniscient_two_rounds(
            9, ((9, 10), (2, 2), (3,), (4,))))
        self.assertTrue(omniscient_two_rounds(
            9, ((9, 2), (10, 5), (3,), (4,))))

    def test_other_primary_variants_still_use_all_their_cards(self):
        for players, expected in ((5, 6), (6, 5)):
            for seed in range(15):
                original = deal(players, Random(seed))
                won, history = play(original, highest, trace=True)
                if not won:
                    self.assertEqual(len(history), expected)
                self.assertLessEqual(len(history), expected)
                self.assertEqual(independent_replay(original, history) > 10,
                                 won)


if __name__ == "__main__":
    unittest.main()
