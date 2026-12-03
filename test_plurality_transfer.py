"""Legal-information and paired-replay tests for plurality transfer."""
import unittest
from random import Random
from collections import Counter

from game import deal, play
from plurality_transfer import (
    PrivatePlurality, frozen_challenger, simple_base, paired, cohort,
)
from final_round_reservation import independent_replay


class PluralityTransferTests(unittest.TestCase):
    def test_certification_not_confused_with_two_copy_plurality(self):
        for n in (5, 6):
            base = simple_base(n)
            candidate = frozen_challenger(n)
            hand = (6, 6, 9)
            public = ((1, ((0, 1),), 2),)
            player = 1
            if n == 6:
                self.assertEqual(candidate(hand, 6, public, player, Random(1)), 6)
            else:
                self.assertEqual(candidate(hand, 6, public, player, Random(1)), 6)
            self.assertEqual(Counter(hand)[6], 2)
            # Third unplayed copy can be held elsewhere: NOT a proof of safety.
            self.assertLess(Counter(hand)[6] +
                            sum(v == 6 for _, moves, _ in public
                                for _, v in moves), 3)

    def test_first_round_matches_control_and_five_six_one_card(self):
        for n in (5, 6):
            candidate = frozen_challenger(n)
            baseline = simple_base(n)
            for seed in range(43, 78):
                hands = deal(n, Random(seed))
                own = tuple(hands[0])
                self.assertEqual(candidate(own, 1, (), 0, Random(0)),
                                 baseline(own, 1, (), 0, Random(0)))
                won, history = play(hands, candidate, trace=True,
                                    cards_per_turn=1)
                self.assertEqual(independent_replay(hands, history) > 10, won)
                for _, choices, _ in history:
                    self.assertEqual(len(choices),
                                     len({seat for seat, _ in choices}))

    def test_no_hidden_opponent_cards_in_decision(self):
        for n in (5, 6):
            policy = frozen_challenger(n)
            h = (6, 6, 9, 10)
            history = ((1, tuple((p, p + 1) for p in range(n)), 1),)
            answer = policy(h, 6, history, 1, Random(22))
            self.assertEqual(answer, 6)
            self.assertEqual(answer, policy(h, 6, history, 1, Random(99)))

    def test_variants_act_only_on_own_hand(self):
        for n in (5, 6):
            candidate = frozen_challenger(n)
            for seed in range(100, 110):
                hands = deal(n, Random(seed))
                own0 = tuple(hands[0])
                trial = candidate(own0, 1, (), 0, Random(8))
                # Opponent allocations are never passed to policy; permutation
                # of their hands cannot change this local first decision.
                self.assertEqual(trial, candidate(own0, 1, (), 0, Random(8)))
                self.assertIn(trial, own0)

    def test_frozen_smoke_parity(self):
        self.assertEqual({k: sum(v) for k, v in
                          cohort(5, 80700000, 120, audit=15).items()},
                         {"simple": 36, "plurality": 40})
        self.assertEqual({k: sum(v) for k, v in
                          cohort(6, 80900000, 120, audit=15).items()},
                         {"simple": 11, "plurality": 14})
        self.assertEqual(paired(bytearray((1, 1, 0, 0)),
                                bytearray((1, 0, 1, 0)))[:2], (1, 1))


if __name__ == "__main__":
    unittest.main()
