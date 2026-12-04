"""Independent one-card/private-observation skeptical gates for opening rollout."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from opening_private_rollout import (
    PrivateOpeningRollout, ForcedOpening, fixed_base,
    hypothetical_hands, private_seed, paired)


class PrivateOpeningTests(unittest.TestCase):
    def test_sampled_hypotheses_preserve_physical_deck(self):
        for n in (4, 5, 6):
            for seat in range(n):
                hands = deal(n, Random(12000 + 10*n + seat))
                original = tuple(sorted(hands[seat]))
                rng = Random(private_seed(n, seat, original))
                for _ in range(12):
                    model = hypothetical_hands(n, seat, original, rng)
                    self.assertEqual(Counter(v for h in model for v in h),
                                     Counter({v: 3 for v in range(1, 11)}))
                    self.assertEqual(tuple(sorted(model[seat])), original)
                    self.assertEqual([len(h) for h in model],
                                     [30//n + int(p < 30%n) for p in range(n)])
            if n == 4:
                self.assertEqual([len(h) for h in model], [8, 8, 7, 7])

    def test_invalid_parameters_fail(self):
        for n in (3, 7):
            with self.assertRaises(ValueError):
                PrivateOpeningRollout(n)
        with self.assertRaises(ValueError):
            PrivateOpeningRollout(6, samples=0)
        with self.assertRaises(ValueError):
            PrivateOpeningRollout(6, penalty=-1)
        with self.assertRaises(ValueError):
            PrivateOpeningRollout(6, seat=6)

    def test_no_hidden_hand_leaks_and_deterministic_private_seed(self):
        for n in (4, 5, 6):
            hands = deal(n, Random(111000 + n))
            first = tuple(hands[0])
            policy = PrivateOpeningRollout(n, samples=14)
            action = policy(first, 1, (), 0, Random(111))
            self.assertIn(action, first)
            # Reallocate every other hand without changing what the seat sees.
            alt = hypothetical_hands(n, 0, first, Random(9999))
            self.assertEqual(action, policy(tuple(alt[0]), 1, (), 0, Random(444)))
            independent = PrivateOpeningRollout(n, samples=14)
            self.assertEqual(action, independent(first, 1, (), 0, Random(555)))
            self.assertEqual(private_seed(n, 0, first),
                             private_seed(n, 0, tuple(reversed(first))))
            self.assertNotIn(id(hands), policy.cache)

    def test_select_only_when_sampled_paired_lower_bound_positive(self):
        for n in (5, 6):
            own = tuple(deal(n, Random(222000+n))[0])
            policy = PrivateOpeningRollout(n, samples=20, penalty=1.0)
            result = policy(own, 1, (), 0, Random(0))
            old, chosen, lower, rescues, regressions = policy.diagnostics[
                tuple(sorted(own))]
            self.assertEqual(result, chosen)
            self.assertIn(chosen, own)
            if old != chosen:
                self.assertGreater(lower, 0)
                self.assertGreater(rescues.get(chosen, 0),
                                   regressions.get(chosen, 0))
            else:
                self.assertGreaterEqual(lower, 0)

    def test_forced_opening_only_changes_one_seat_one_round(self):
        n = 6
        base = fixed_base(n)
        hands = deal(n, Random(330000))
        action = sorted(set(hands[0]))[-1]
        forced = ForcedOpening(base, 0, action)
        _, trace = play(hands, forced, trace=True, cards_per_turn=1)
        self.assertEqual(dict(trace[0][1])[0], action)
        remaining = [list(h) for h in hands]
        for p, v in trace[0][1]:
            remaining[p].remove(v)
        if len(trace) > 1:
            t = trace[0][2]
            for p, card in trace[1][1]:
                self.assertEqual(card, base(tuple(remaining[p]), t,
                                            trace[:1], p, Random(0)))

    def test_actual_engine_and_independent_replay_for_all_counts(self):
        for n in (4, 5, 6):
            challenger = PrivateOpeningRollout(n, samples=8)
            for seed in range(440000+n*10, 440002+n*10):
                hands = deal(n, Random(seed))
                a, history = play(hands, challenger, trace=True,
                                  cards_per_turn=1)
                self.assertEqual(a, independent_replay(hands, history) > 10)
                for r, (_t, moves, _after) in enumerate(history):
                    self.assertEqual(len(moves),
                                     sum(len(hand) > r for hand in hands))
                if n == 4:
                    self.assertEqual([len(h) for h in hands],
                                     [8, 8, 7, 7])

    def test_paired_statistics(self):
        r, l, delta, half = paired([1, 0, 1, 0], [0, 1, 1, 0])
        self.assertEqual((r, l, delta), (1, 1, 0))
        self.assertGreater(half, 0)


if __name__ == "__main__":
    unittest.main()
