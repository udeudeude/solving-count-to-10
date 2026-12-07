"""Skeptical H202 rank-one placement certificate and original-game replay."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h186_count_certificate_standard import CountCertificateCharter, SIZES
from h202_zero_claim_rescue_standard import (
    H202ZeroClaimCharter, rank_one_topology, EXPECTED,
)


class H202IndependentTests(unittest.TestCase):
    def test_exact_4060_physical_placements_all_primary_variants(self):
        for count in (4, 5, 6):
            got = rank_one_topology(count)
            self.assertEqual(got[0], EXPECTED[count][0])
            self.assertEqual(got[1:3], EXPECTED[count][1:])
            self.assertEqual(got[3:], (4060, 4060))
        self.assertEqual(rank_one_topology(6)[2] - rank_one_topology(6)[1], 125)

    def test_live_original_game_and_deadlines(self):
        for count in (4, 5, 6):
            rules = (CountCertificateCharter(count, "count_rotate_certificate"),
                     H202ZeroClaimCharter(count))
            for j in range(80):
                seed = 1120000000 + count * 10000 + j
                hands = deal(count, Random(seed))
                self.assertEqual(tuple(map(len, hands)), SIZES[count])
                self.assertEqual(Counter(v for hand in hands for v in hand),
                                 Counter({rank: 3 for rank in range(1, 11)}))
                histories = []
                for policy in rules:
                    won, history = play(hands, policy, Random(seed + 10000000),
                                        trace=True, cards_per_turn=1)
                    self.assertEqual(independent_replay(hands, history) > 10, won)
                    self.assertTrue(all(
                        tuple(seat for seat, _value in moves) ==
                        tuple(seat for seat, hand in enumerate(hands)
                              if len(hand) > round_index)
                        for round_index, (_before, moves, _after) in enumerate(history)))
                    claimed = next((r + 1 for r, (before, _choices, after)
                                    in enumerate(history) if before == 1 and after > 1),
                                   None)
                    self.assertIsNotNone(claimed)
                    self.assertLessEqual(claimed, 2 if count == 4 else 3)
                    histories.append(history)
                if count in (4, 5):
                    self.assertEqual(histories[0], histories[1])

    def test_frozen_claimant_certificate_and_public_only_evidence(self):
        with self.assertRaises(ValueError):
            H202ZeroClaimCharter(3)
        policy = H202ZeroClaimCharter(6)
        # First-round zero claims means three distinct 1s outside seats 0/1.
        # Public fake history is used only to exercise private decision branch;
        # it supplies no opponent cards and is not asserted as a physical deal.
        no_claim = ((1, tuple((i, 9) for i in range(6)), 1),)
        self.assertEqual(policy((1, 2, 3, 4), 1, no_claim, 2, Random(0)), 1)
        self.assertNotEqual(policy((1, 2, 3, 4), 1, no_claim, 3, Random(0)), 1)
        no_claim_twice = no_claim + ((1, tuple((i, 8) for i in range(6)), 1),)
        self.assertEqual(policy((1, 2, 3), 1, no_claim_twice, 3, Random(0)), 1)
        self.assertNotEqual(policy((1, 2, 3), 1, no_claim_twice, 4, Random(0)), 1)


if __name__ == "__main__":
    unittest.main()
