"""Skeptical tests for H215's exact physically legal FOUR codebook portfolio."""
import unittest
from random import Random
from game import deal, play
from final_round_reservation import independent_replay
from h189_count_four import H189CountFour, h189_count_four_plan
from h215_four_portfolio import (
    H215FourPortfolio, MODE, SEEDS, cohort, h215_four_plan)
from h186_count_certificate_standard import CountCertificateCharter


class H215Skeptic(unittest.TestCase):
    def test_exact_original_deal_support_and_score(self):
        for k in range(12):
            seed = 1333400000+k
            hands = deal(4, Random(seed))
            self.assertEqual(tuple(map(len, hands)), (8, 8, 7, 7))
            old_win, old_history = play(hands, H189CountFour(),
                                        Random(seed+10000000), trace=True)
            new_win, new_history = play(hands, H215FourPortfolio(),
                                        Random(seed+10000000), trace=True)
            self.assertEqual(old_history[:6], new_history[:6])
            self.assertEqual(independent_replay(hands, old_history) > 10, old_win)
            self.assertEqual(independent_replay(hands, new_history) > 10, new_win)
            if len(old_history) <= 6:
                continue
            tables, (nworlds, mass, old, best, start, changed) = (
                h215_four_plan(old_history[:6]))
            old_tables, old_info = h189_count_four_plan(old_history[:6], MODE, 2)
            self.assertEqual(old_info[1], old)
            self.assertEqual(old_info[2], mass)
            self.assertEqual(old_info[3], nworlds)
            self.assertTrue(0 <= old <= best <= mass)
            self.assertGreaterEqual(changed, 0)
            left = [list(h) for h in hands]
            for _t, moves, _after in old_history[:6]:
                self.assertEqual(tuple(seat for seat, _v in moves),
                                 (0, 1, 2, 3))
                for seat, value in moves:
                    left[seat].remove(value)
            self.assertEqual(tuple(map(len, left)), (2, 2, 1, 1))
            for seat in (0, 1):
                own = tuple(sorted(left[seat]))
                self.assertIn(own, tables[seat])
                self.assertIn(own, old_tables[seat])
                self.assertIn(tables[seat][own], own)
                self.assertEqual(dict(new_history[6][1])[seat],
                                 tables[seat][own])

    def test_invalid_public_history_and_no_hidden_hand_channel(self):
        with self.assertRaises(ValueError):
            h215_four_plan(())
        self.assertNotIn("hands", H215FourPortfolio.__call__.__code__.co_varnames)
        self.assertEqual(len(SEEDS), 2)
        for h in ((1, 3), (1, 7, 8)):
            result = H215FourPortfolio()(h, 1, (), 0, Random(0))
            self.assertEqual(result, CountCertificateCharter(4, MODE)(
                h, 1, (), 0, Random(0)))

    def test_original_four_five_six_one_card_source(self):
        # H215 must not change the rules used in the source simulator.
        for players in (4, 5, 6):
            for seed in range(4):
                hands = deal(players, Random(1333500000+100*players+seed))
                self.assertEqual(tuple(map(len, hands)),
                                 {4:(8,8,7,7), 5:(6,)*5, 6:(5,)*6}[players])
                policy = (H215FourPortfolio() if players == 4
                          else CountCertificateCharter(players,
                                                       "count_rotate_certificate"))
                win, trace = play(hands, policy, Random(seed),
                                  cards_per_turn=1, trace=True)
                self.assertEqual(independent_replay(hands, trace)>10, win)
                for round_num, (_before, moves, _after) in enumerate(trace):
                    seats = tuple(p for p, _v in moves)
                    self.assertEqual(seats, tuple(
                        p for p, h in enumerate(hands) if len(h)>round_num))

    def test_frozen_seed_guard_without_peeking_at_outcomes(self):
        # Never evaluate preregistered holdout deals in skepticism tests.
        self.assertRaises(ValueError, cohort, 1333400000, 3)
        self.assertEqual(SEEDS, (1331400000, 1332400000))


if __name__ == "__main__":
    unittest.main()
