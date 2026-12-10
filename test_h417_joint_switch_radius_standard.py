import unittest
from random import Random
from collections import Counter
from itertools import product

from h417_joint_switch_radius_standard import (
    STARTS, EXPECTED_HANDS, exact_tail_win, oracle_radius, audit_one)

class TestH417(unittest.TestCase):
    def test_known_h416_one_winning_joint_action(self):
        hands = [[9,8],[7,5],[6,4],[10,7],[5,6]]
        pre = (9,7,6,7,5)
        post = (8,7,6,7,5)
        a=oracle_radius(5,5,hands,pre)
        b=oracle_radius(5,5,hands,post)
        self.assertEqual((a["options"],a["winning_options"],a["minimum_joint_switches"]),
                         (32,1,4))
        self.assertEqual((b["options"],b["winning_options"],b["minimum_joint_switches"]),
                         (32,1,3))
        self.assertEqual(tuple(a["nearest_joint_action"]),(8,5,4,7,6))
        self.assertTrue(exact_tail_win(5,5,hands,(8,5,4,7,6)))

    def test_four_unused_cards_do_not_add_eighth_round(self):
        hands=[[10,9],[1,2],[3],[4]]
        data=oracle_radius(4,10,hands,(9,1,3,4))
        self.assertEqual(data["options"],4)
        self.assertEqual(data["minimum_joint_switches"],1)
        self.assertEqual(data["winning_options"],2)
        self.assertFalse(exact_tail_win(4,10,hands,(9,1,3,4)))

    def test_six_last_row_forced_exact(self):
        hands=[[1,2],[3,4],[5,6],[10,8],[9,10],[1,2]]
        d=oracle_radius(6,10,hands,(1,3,5,10,10,1))
        self.assertEqual(d["options"],64)
        self.assertEqual(d["winning_options"],32)
        self.assertEqual(d["minimum_joint_switches"],1)

    def test_impossible_and_validation(self):
        hands=[[1,2],[3,4],[5],[6]]
        self.assertIsNone(oracle_radius(4,10,hands,(1,3,5,6))["minimum_joint_switches"])
        with self.assertRaises(ValueError):
            oracle_radius(4,10,hands,(9,3,5,6))
        with self.assertRaises(ValueError):
            exact_tail_win(5,1,[[1,2]]*5,(9,1,1,1,1))
        with self.assertRaises(ValueError):
            oracle_radius(4,10,[[1,2]]*4,(1,1,1,1))

    def test_genuine_original_game_small_sample(self):
        for players in (4,5,6):
            for seed in STARTS[players]:
                d=audit_one(players,seed)
                self.assertIs(d["champion_won"],True if d["already_won_before_cut"] else d["minimum_joint_switches"]==0)
                if not d["already_won_before_cut"]:
                    self.assertLessEqual(d["options"],{4:4,5:32,6:64}[players])
                    self.assertEqual(d["physically_extinct"],False if d["winning_options"] else d["physically_extinct"])

if __name__=="__main__": unittest.main()
