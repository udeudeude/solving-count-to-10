"""Independent one-card and public-inference checks for plurality rescue."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from reverse_clock import reverse_four
from plurality_rescue import PluralityRescue, cohort
from final_round_reservation import independent_replay


class PluralityRescueTests(unittest.TestCase):
    def test_frozen_smoke_and_canonical_clock_parity(self):
        samples = cohort(53000000, 100, audit=15)
        self.assertEqual(sum(samples["reverse"]), 63)
        self.assertEqual(sum(samples["plurality"]), 64)

    def test_local_condition_and_no_illegal_card(self):
        base = reverse_four("all")
        amended = PluralityRescue()
        flips = 0
        for seed in range(70700000, 70700500):
            hands = deal(4, Random(seed))
            won, hist = play(hands, amended, trace=True, cards_per_turn=1)
            self.assertEqual(independent_replay(hands, hist) > 10, won)
            remaining = [list(h) for h in hands]
            for r, (target, moves, after) in enumerate(hist):
                prior = hist[:r]
                for p, card in moves:
                    old = base(tuple(remaining[p]), target, prior, p, Random(0))
                    if card != old:
                        flips += 1
                        self.assertGreaterEqual(r, 4)
                        self.assertGreaterEqual(remaining[p].count(target), 2)
                        self.assertEqual(card, target)
                    self.assertIn(card, remaining[p])
                for p, card in moves:
                    remaining[p].remove(card)
        self.assertGreater(flips, 0)

    def test_obsolete_play_absences_still_sound(self):
        # The new exception can only force a CURRENT target, never an
        # obsolete number, so obsolete-based inference should remain valid.
        policy = PluralityRescue()
        for seed in range(70701000, 70701120):
            initial = deal(4, Random(seed))
            _, hist = play(initial, policy, trace=True, cards_per_turn=1)
            remaining = [Counter(h) for h in initial]
            for r, (target, moves, after) in enumerate(hist):
                absent = policy.baseline.public_absences(hist[:r])
                for p in range(4):
                    self.assertFalse(
                        absent[p] & {v for v, count in remaining[p].items() if count > 0},
                        (seed, r, p))
                for p, card in moves:
                    self.assertGreater(remaining[p][card], 0)
                    remaining[p][card] -= 1

    def test_four_player_unequal_hands_and_determinism(self):
        policy = PluralityRescue()
        for seed in range(70702000, 70702030):
            hands = deal(4, Random(seed))
            self.assertEqual(sorted(map(len, hands)), [7, 7, 8, 8])
            self.assertEqual(play(hands, policy, trace=True),
                             play(hands, policy, trace=True))


if __name__ == "__main__":
    unittest.main()
