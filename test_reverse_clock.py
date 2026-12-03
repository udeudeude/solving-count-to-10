"""Independent legality, inference, and backward-compatibility tests."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from free_absence import FreeAbsence
from multiplayer_results import coordinated, NUMBER_OF_PLAYERS
from final_round_reservation import independent_replay
from reverse_clock import MovingClock, reverse_four


def audit_absences(hands, policy, history):
    remaining = [list(hand) for hand in hands]
    target = 1
    for r, (before, moves, after) in enumerate(history):
        assert before == target
        inferred = policy.public_absences(history[:r])
        for p, cards in enumerate(remaining):
            assert not (inferred[p] & set(cards)), (p, r, inferred[p], cards)
        counts = Counter(v for _, v in moves)
        for p, value in moves:
            assert value in remaining[p]
            remaining[p].remove(value)
        while target <= 10 and counts[target] == 1:
            target += 1
        assert target == after


class ReverseClockTests(unittest.TestCase):
    def test_forward_reproduces_existing_one_card_champions(self):
        for n, horizon in ((4, 1), (5, 3), (6, 3)):
            NUMBER_OF_PLAYERS[0] = n
            incumbent = coordinated(horizon=horizon, certificate_first=True)
            forward = MovingClock(n, 1, horizon, "none")
            for seed in range(11000000, 11000100):
                hands = deal(n, Random(seed))
                self.assertEqual(play(hands, incumbent, trace=True),
                                 play(hands, forward, trace=True),
                                 (n, seed))

    def test_forward_public_reroute_reproduces_free_absence(self):
        base = FreeAbsence(4, 1, "all")
        adapted = MovingClock(4, 1, 1, "all")
        for seed in range(11010000, 11010200):
            hands = deal(4, Random(seed))
            self.assertEqual(play(hands, base, trace=True),
                             play(hands, adapted, trace=True), seed)

    def test_reverse_absence_sound_against_hidden_hands(self):
        for mode in ("none", "target", "all"):
            policy = reverse_four(mode)
            for seed in range(11020000, 11020200):
                hands = deal(4, Random(seed))
                won, history = play(hands, policy, trace=True)
                audit_absences(hands, policy, history)
                self.assertEqual(independent_replay(hands, history) > 10, won)

    def test_different_hidden_worlds_cannot_change_local_choice(self):
        policy = reverse_four("all")
        for seed in range(11030000, 11030050):
            hands = deal(4, Random(seed))
            _, history = play(hands, policy, trace=True)
            # The public transcript plus one player's surviving hand alone
            # determines the policy output; other hands are never supplied.
            state = [list(h) for h in hands]
            for before, moves, after in history:
                for p, value in moves:
                    if not state[p]:
                        continue
                    self.assertEqual(
                        policy(tuple(state[p]), before,
                               history[:len(hands[0])-len(state[0])],
                               p, Random(1)),
                        policy(tuple(state[p]), before,
                               history[:len(hands[0])-len(state[0])],
                               p, Random(999)))
                for p, value in moves:
                    state[p].remove(value)

    def test_certified_target_is_prioritized(self):
        policy = reverse_four()
        hand = (1, 1, 1, 6)
        self.assertEqual(policy(hand, 1, (), 3, Random(0)), 1)

    def test_validates_parameters(self):
        with self.assertRaises(ValueError):
            MovingClock(3)
        with self.assertRaises(ValueError):
            MovingClock(4, reroute="uncertain")


if __name__ == "__main__":
    unittest.main()
