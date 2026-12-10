"""Skeptical independent checks for H366. No fresh championship holdouts."""
from collections import Counter
from itertools import product
from random import Random
import unittest

from game import deal, play
from final_round_reservation import independent_replay
from h366_terminal_synergy_atlas import (
    WITNESSES, certify, construct_physical, terminal_outcome,
    advance, oracle_two_rounds, original_deal_atlas,
)

def separate_target(t, values):
    c = {rank: sum(x == rank for x in values) for rank in range(1, 11)}
    for value in range(t, 11):
        if c[value] != 1:
            return value
    return 11

class H366IndependentSkeptic(unittest.TestCase):
    def test_independent_exact_mask_exhaustion(self):
        for n in (5, 6):
            w = WITNESSES[n]
            self.assertEqual(len(w["public_rows"]), {5: 4, 6: 3}[n])
            hands = construct_physical(w)
            self.assertEqual(Counter(x for h in hands for x in h),
                             Counter({i: 3 for i in range(1, 11)}))
            t = 1
            for row in w["public_rows"]:
                t = separate_target(t, row)
            self.assertEqual(t, 5)
            winning = []
            for mask in range(1 << n):
                chosen = [p[(mask >> i) & 1]
                          for i, p in enumerate(w["private_pairs"])]
                last = [p[1 - ((mask >> i) & 1)]
                        for i, p in enumerate(w["private_pairs"])]
                score = separate_target(separate_target(t, chosen), last)
                self.assertEqual(score > 10,
                                 terminal_outcome(t, w["private_pairs"], mask))
                if score > 10:
                    winning.append(mask)
            self.assertEqual(tuple(winning), w["all_winning_masks"])
            losing = w["losing_mask"]
            self.assertEqual(min((losing ^ mask).bit_count()
                                 for mask in winning), w["minimum_flips"])
            self.assertEqual(certify(w)["minimum_joint_changes"],
                             w["minimum_flips"])

    def test_one_card_game_engine_and_public_own_hand_boundary(self):
        for n in (4, 5, 6):
            cards = deal(n, Random(236600000 + n))
            self.assertEqual(sorted(map(len, cards)), {
                4: [7, 7, 8, 8], 5: [6] * 5, 6: [5] * 6}[n])
            seen = []
            def policy(own, target, public, seat, rng):
                seen.append((seat, len(own), len(public)))
                return min(own)
            won, history = play(cards, policy, trace=True, cards_per_turn=1)
            self.assertEqual((independent_replay(cards, history) > 10), won)
            self.assertEqual(len(history), {4: 7, 5: 6, 6: 5}[n])
            self.assertTrue(seen)
            self.assertTrue(all(len(h[1]) == n for h in history))

    def test_exhaustive_oracle_against_second_independent_enumerator(self):
        # Validate the subtle FOUR case where each long seat has a *choice*
        # in its final legal round, and leaves one card unused.
        examples = [
            ([[8, 9, 10], [2, 5, 6], [4, 7], [1, 3]], 7),
            ([[1, 3], [2, 5], [4, 7], [6, 9], [8, 10]], 7),
            ([[1, 3], [2, 5], [4, 7], [6, 9], [8, 10], [3, 5]], 7),
        ]
        for hands, t in examples:
            n = len(hands)
            initial = tuple(h[0] for h in hands)
            computed = oracle_two_rounds(hands, t, initial)
            feasible = []
            for row in product(*[tuple(dict.fromkeys(h)) for h in hands]):
                left = [list(h) for h in hands]
                for seat, value in enumerate(row):
                    left[seat].remove(value)
                success = separate_target(t, row) > 10
                if not success:
                    success = any(separate_target(
                        separate_target(t, row), later) > 10
                        for later in product(*[
                            tuple(dict.fromkeys(h)) for h in left]))
                if success:
                    feasible.append(sum(a != b for a, b in zip(row, initial)))
            self.assertEqual(computed, min(feasible) if feasible else None)

    def test_fresh_one_deal_atlas_all_primary_variants(self):
        for n in (4, 5, 6):
            a = original_deal_atlas(n, 236600001000 + n, 1)
            stats = a["stats"]
            self.assertEqual(a["games"], 1)
            self.assertEqual(stats.get("actual_wins", 0) <= 1, True)
            self.assertEqual(stats.get("genie_only_rescues", 0) +
                             stats.get("actual_wins", 0) <= 1, True)
            self.assertIn("NOT playable", a["warning"])

if __name__ == "__main__":
    unittest.main()
