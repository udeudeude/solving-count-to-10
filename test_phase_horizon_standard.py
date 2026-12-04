"""Independent legality and frozen-model tests of the horizon study."""
import unittest
from random import Random
from game import deal, play
from public_inference import PublicInference
from phase_horizon_standard import (
    HorizonSchedule, candidate_names, cohort, human_base,
    established_simple,
)
from final_round_reservation import independent_replay


class HorizonScheduleTests(unittest.TestCase):
    def test_cardinality_and_precommitted_grid(self):
        for n in (4, 5, 6):
            candidates = candidate_names(n)
            self.assertEqual(len(candidates), 24)
            self.assertEqual(len(set(candidates.values())), 24)
            self.assertTrue(all(p.early != p.late for p in candidates.values()))

    def test_constant_phase_matches_actual_policy_for_all_private_states(self):
        for n in (4, 5, 6):
            for h in (1, 3, 5):
                old = PublicInference(n, "cycle", "owner_certificate", h)
                for switch in (1, 2, 3, 4):
                    p = HorizonSchedule(n, h, h, switch)
                    for seed in (104000002, 104000013, 104000047):
                        hands = deal(n, Random(seed))
                        a = play(hands, old, trace=True, cards_per_turn=1)
                        b = play(hands, p, trace=True, cards_per_turn=1)
                        self.assertEqual(a, b, (n, h, switch, seed))

    def test_one_card_replay_and_unequal_hands(self):
        for n in (4, 5, 6):
            self.assertEqual(sorted(map(len, deal(n, Random(4)))),
                             sorted([30 // n + int(p < 30 % n)
                                     for p in range(n)]))
            for candidate in (HorizonSchedule(n, 1, 5, 2),
                              HorizonSchedule(n, 5, 1, 4),
                              human_base(n), established_simple(n)):
                for seed in (104000021, 104000032, 104000043):
                    hands = deal(n, Random(seed))
                    won, history = play(hands, candidate, trace=True,
                                        cards_per_turn=1)
                    self.assertEqual(independent_replay(hands, history) > 10,
                                     won)
                    self.assertTrue(all(len(moves) ==
                        len(set(p for p, _ in moves)) for _, moves, _ in history))

    def test_future_public_history_only_and_own_hand_only(self):
        for n in (4, 5, 6):
            p = HorizonSchedule(n, 1, 5, 3)
            for seed in range(104000050, 104000057):
                hands = deal(n, Random(seed))
                for seat in range(n):
                    prior = p(tuple(hands[seat]), 1, (), seat, Random(0))
                    self.assertIn(prior, hands[seat])
                    self.assertEqual(prior, p(tuple(hands[seat]), 1,
                                              (), seat, Random(99)))
                    # Opponents are not even parameters to the policy call.
                win, hist = play(hands, p, trace=True, cards_per_turn=1)
                self.assertEqual(independent_replay(hands, hist) > 10, win)

    def test_paired_samples_reproducible(self):
        for n in (4, 5, 6):
            policies = {"base": human_base(n),
                        "switch": HorizonSchedule(n, 5, 1, 2)}
            a = cohort(n, 104100000 + n * 1000, 12, policies, audit=3)
            b = cohort(n, 104100000 + n * 1000, 12, policies, audit=3)
            self.assertEqual(a, b)


if __name__ == "__main__":
    unittest.main()
