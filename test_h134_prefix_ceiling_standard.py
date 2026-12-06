"""H134 skeptical cross-check: original engine and exhaustive two-round oracle."""
import unittest
from itertools import product
from random import Random

from game import deal, play
from h134_prefix_ceiling_standard import (
    CUT, OPENINGS, advance, common_prefix,
    missing_rank_certificate, omniscient_two_rounds,
)
from standard_champions import pre_h160_standard, pre_h141_five


class H134PrefixCeilingTests(unittest.TestCase):
    def test_source_prefix_and_ceiling_for_all_primary_counts(self):
        for n in (4, 5, 6):
            for seed in range(853000000 + 1000*n,
                              853000000 + 1000*n + 8):
                cards = deal(n, Random(seed))
                target, opening, residual = common_prefix(cards, n, seed)
                won, actual = play(cards, (pre_h141_five() if n==5 else pre_h160_standard(n)),
                                   Random(seed+10000000), trace=True,
                                   cards_per_turn=1)
                self.assertEqual(actual[:len(opening)], opening)
                possible = omniscient_two_rounds(target, residual)
                if won:
                    self.assertTrue(possible)
                if missing_rank_certificate(target, opening):
                    self.assertFalse(possible)

    def test_centralized_oracle_equals_all_legal_original_source_completions(self):
        # For each fixed physically possible original deal, brute-force
        # every fourth/fifth/sixth/seventh-round seat prescription using
        # original game.play, without relying on the oracle's target formula.
        for n in (4, 5, 6):
            for seed in (854000000+n*1000, 854000001+n*1000):
                cards = deal(n, Random(seed))
                target, opening, residual = common_prefix(cards, n, seed)
                predicted = omniscient_two_rounds(target, residual)
                if target > 10:
                    self.assertTrue(predicted)
                    continue
                seats = [p for p, hand in enumerate(residual) if hand]
                brute = False
                for values in product(*(sorted(set(residual[p]))
                                        for p in seats)):
                    prescription = dict(zip(seats, values))
                    base = OPENINGS[n]()

                    def forced(hand, current, history, seat, rng):
                        if len(history) < CUT[n]:
                            return base(hand, current, history, seat, rng)
                        if len(history) == CUT[n]:
                            return prescription[seat]
                        return hand[0]

                    outcome = play(cards, forced, Random(seed+10000000),
                                   cards_per_turn=1)
                    brute |= bool(outcome)
                self.assertEqual(brute, predicted, (n, seed))

    def test_ceiling_is_not_a_live_strategy(self):
        with self.assertRaises(ValueError):
            omniscient_two_rounds(1, ((1,2,3),))
        with self.assertRaises(ValueError):
            common_prefix(((1,),), 3, 123)


if __name__ == "__main__":
    unittest.main()
