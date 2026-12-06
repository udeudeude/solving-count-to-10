"""Skeptical independent protocol and game checks for H181."""
import unittest
from random import Random

from game import deal
from h181_champion_anchored_thinning_standard import (
    ChampionAnchoredThinning, MODES, cohort)
from standard_champions import pre_h191_standard


class TestH181(unittest.TestCase):
    def test_deterministic_private_hand_selection(self):
        for players in (4,5,6):
            for mode in MODES:
                pol = ChampionAnchoredThinning(players, mode)
                for k in range(12):
                    hands = deal(players, Random(993000000 + 1000*players + k))
                    for seat, hand in enumerate(hands):
                        self.assertEqual(pol.selected(tuple(hand), seat),
                                         pol.selected(tuple(reversed(hand)), seat))
                        action = pol(tuple(hand), 1, (), seat, Random(0))
                        self.assertIn(action, hand)

    def test_only_eligible_first_round_rank_one_moves_change(self):
        for players in (4,5,6):
            champion = pre_h191_standard(players)
            for k in range(24):
                hands = deal(players, Random(993100000 + players*1000 + k))
                for seat, hand in enumerate(hands):
                    usual = champion(tuple(hand), 1, (), seat, Random(0))
                    for mode in MODES:
                        op = ChampionAnchoredThinning(players, mode)
                        chosen = op(tuple(hand), 1, (), seat, Random(0))
                        if chosen != usual:
                            self.assertIn(1, hand)
                            self.assertTrue(op.selected(tuple(hand), seat))
                            if mode == "boost20":
                                self.assertEqual(chosen, 1)
                            else:
                                self.assertEqual(usual, 1)
                                self.assertNotEqual(chosen, 1)
                        if 1 not in hand:
                            self.assertEqual(usual, chosen)

    def test_invalid_modes_and_player_count(self):
        with self.assertRaises(ValueError):
            ChampionAnchoredThinning(3, "thin20_spare")
        with self.assertRaises(ValueError):
            ChampionAnchoredThinning(6, "unregistered")

    def test_original_engine_replay_and_four_unequal_hands(self):
        for players in (4,5,6):
            result = cohort(players, 993200000 + players*1000, 3, audit=3)
            self.assertEqual(set(result), {"champion", *MODES})
            self.assertTrue(all(len(x) == 3 for x in result.values()))


if __name__ == "__main__":
    unittest.main()
