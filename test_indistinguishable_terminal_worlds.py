"""Source-engine physical replay and exhaustive two-world impossibility tests."""
import unittest
from collections import Counter
from itertools import product
from random import Random

from game import play
from final_round_reservation import independent_replay
from terminal_ceiling_standard import winning_terminal_profiles
from indistinguishable_terminal_worlds import (
    WITNESSES, common_public_prefix, physical_initial_hands,
    terminal_winners, certified_conflict, conditional_focal_ceiling,
    one_bit_signaling_policy,
)


class IndistinguishableWorlds(unittest.TestCase):
    def test_source_engine_and_all_terminal_actions(self):
        for n in (5, 6):
            prefix, winner_sets, demanded = certified_conflict(n)
            cutoff = 30 // n - 2
            self.assertEqual(len(prefix), cutoff)
            self.assertEqual(prefix[-1][2], 3)
            observations = []
            for world, expected_winners in zip(WITNESSES[n], winner_sets):
                initial = physical_initial_hands(n, world)
                self.assertEqual(sorted(map(len, initial)), [30 // n] * n)
                self.assertEqual(Counter(v for h in initial for v in h),
                                 Counter({v: 3 for v in range(1, 11)}))
                seen = []

                def opening(hand, target, history, player, rng):
                    if len(history) < cutoff:
                        desired = dict(prefix[len(history)][1])[player]
                        return desired if desired in hand else min(hand)
                    if player == 0 and len(history) == cutoff:
                        seen.append((tuple(hand), target, history, player))
                    return hand[0]

                # This opening is a bona fide legal local policy with fallback.
                _, hist = play(initial, opening, Random(7), True, 1)
                self.assertEqual(hist[:cutoff], prefix)
                self.assertEqual(len(seen), 1)
                observations.append(seen[0])
                self.assertEqual(seen[0][0], WITNESSES[n][0][0])

                brute_winners = []
                for bits in product((0, 1), repeat=n):
                    # Outside auditor ONLY: a plan chosen with complete world
                    # information is replayed to verify physical possibilities.
                    def audit_policy(hand, target, history, player, rng):
                        if len(history) < cutoff:
                            return dict(prefix[len(history)][1])[player]
                        if len(history) == cutoff:
                            return world[player][bits[player]]
                        return hand[0]

                    win, replay = play(initial, audit_policy, Random(7), True, 1)
                    self.assertEqual(independent_replay(initial, replay)>10, win)
                    self.assertTrue(all(
                        tuple(p for p, _ in moves) == tuple(range(n))
                        for _, moves, _ in replay))
                    if win:
                        brute_winners.append(bits)
                self.assertEqual(tuple(brute_winners), expected_winners)
                self.assertEqual(tuple(brute_winners),
                                 terminal_winners(world, 3))
                self.assertEqual(tuple(brute_winners),
                                 winning_terminal_profiles(world, 3))
            self.assertEqual(observations[0], observations[1])
            self.assertEqual(demanded, (frozenset({1}), frozenset({0})))

    def test_exact_labeled_card_census(self):
        expected = {
            5: (2520, 1008, 576, 432, (432, 432, 144)),
            6: (113400, 84240, 58320, 25920, (25920, 25920, 32400)),
        }
        for n, values in expected.items():
            stats, total, oracle, capped, gap = conditional_focal_ceiling(n)
            self.assertEqual((total, oracle, capped, gap), values[:4])
            self.assertEqual(tuple(stats[k] for k in
                                   ("only_0", "only_1", "both")), values[4])
            self.assertEqual(oracle-capped,
                             min(stats["only_0"], stats["only_1"]))


    def test_preagreed_public_timing_beacon_resolves_both_worlds(self):
        for n in (5, 6):
            cutoff = 30 // n - 2
            policy = one_bit_signaling_policy(n)
            records = []
            for world in WITNESSES[n]:
                initial = physical_initial_hands(n, world)
                won, trace = play(initial, policy, Random(314), True, 1)
                self.assertEqual(independent_replay(initial, trace), 11)
                self.assertTrue(won)
                self.assertEqual(trace[cutoff-1][2], 3)
                records.append(trace)
            # Private marker produces a public attributable timing signal.
            self.assertNotEqual(dict(records[0][1][1])[1],
                                dict(records[1][1][1])[1])
            # Both still spend the IDENTICAL physical multiset before endgame.
            self.assertEqual(Counter(v for _, moves, _ in records[0][:cutoff]
                                     for _, v in moves),
                             Counter(v for _, moves, _ in records[1][:cutoff]
                                     for _, v in moves))
            # Exactly two earlier seat-1 timestamps differ, not extra plays.
            for r in range(cutoff):
                for seat in range(n):
                    if seat == 1 and r in (1, 2):
                        continue
                    self.assertEqual(dict(records[0][r][1])[seat],
                                     dict(records[1][r][1])[seat])
            self.assertEqual(
                [dict(records[0][r][1])[1] for r in (1,2)],
                [dict(records[1][r][1])[1] for r in (2,1)])

    def test_opposite_choices_impossible_to_unify(self):
        for n in (5, 6):
            _, winners, demanded = certified_conflict(n)
            for bit in (0, 1):
                self.assertFalse(all(any(w[0] == bit for w in options)
                                     for options in winners))
            self.assertFalse(demanded[0] & demanded[1])


if __name__ == "__main__":
    unittest.main()
