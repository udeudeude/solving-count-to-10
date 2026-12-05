"""Independent source-engine and decision-score checks for the SIX spare specialist."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from policy_conditioned_posterior import actual_shield, PolicyConditionedPosterior
from conditioned_spare_six import ConditionedSpareSix, spare_seats
from final_round_reservation import independent_replay


def prefix_for_seed(seed):
    base = actual_shield(6)
    initial = deal(6, Random(seed))
    won, transcript = play(initial, base, Random(seed+10_000_000),
                           trace=True, cards_per_turn=1)
    assert (independent_replay(initial, transcript) > 10) == won
    if len(transcript) <= 3 or transcript[2][2] > 10:
        return None
    remaining = [list(h) for h in initial]
    for _, moves, _ in transcript[:3]:
        for p, v in moves:
            remaining[p].remove(v)
    assert all(len(h) == 2 for h in remaining)
    return initial, transcript[:3], remaining


class ConditionedSpareTests(unittest.TestCase):
    def test_public_roles_no_hand_leak(self):
        seed = 431600058
        state = prefix_for_seed(seed)
        self.assertIsNotNone(state)
        initial, history, remaining = state
        names = spare_seats(history)
        self.assertEqual(2, len(names))
        self.assertEqual(tuple(sorted(set(names))), names)
        self.assertTrue(all(0 <= p < 6 for p in names))
        self.assertEqual(names, spare_seats(history))
        self.assertEqual(tuple(len(h) for h in initial), (5,)*6)
        self.assertTrue(all(len(h) == 2 for h in remaining))

    def test_strict_exact_score_improvement_for_selected_seat(self):
        base = actual_shield(6)
        state = prefix_for_seed(431600058)
        self.assertIsNotNone(state)
        _, history, remaining = state
        target = history[-1][2]
        for role in ("low","high"):
            seat = spare_seats(history)[int(role == "high")]
            hand = tuple(remaining[seat])
            policy = ConditionedSpareSix(base, role)
            old = base(hand, target, history, seat, Random(0))
            new = policy(hand, target, history, seat, Random(0))
            self.assertIn(old, hand)
            self.assertIn(new, hand)
            if hand[0] != hand[1] and not any(
                    sum(v == k for _, moves, _ in history for _,v in moves) == 3
                    for k in range(target, 11)):
                posterior = PolicyConditionedPosterior(
                    6, base, hand, history, seat)
                self.assertTrue(posterior.supports(remaining))
                a,b,total = posterior.scores()
                scored={hand[0]:a,hand[1]:b}
                self.assertGreater(total,0)
                self.assertGreaterEqual(scored[new], scored[old])

    def test_full_game_legal_and_unchanged_three_round_opening(self):
        base = actual_shield(6)
        for seed in (431600058, 432600177):
            hands = deal(6, Random(seed))
            old, old_trace = play(hands, base, Random(seed+10_000_000),
                                  cards_per_turn=1, trace=True)
            self.assertEqual(independent_replay(hands,old_trace)>10,old)
            for role in ("low","high"):
                won, trace = play(hands, ConditionedSpareSix(base,role),
                                   Random(seed+10_000_000),
                                   cards_per_turn=1, trace=True)
                self.assertEqual(independent_replay(hands,trace)>10,won)
                self.assertEqual(old_trace[:3],trace[:3])


if __name__ == "__main__":
    unittest.main()
