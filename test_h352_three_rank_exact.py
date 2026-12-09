"""Independent H352 skeptical checks: physical hands, six-standard boundaries,
weighted original 30-slot exact arithmetic, and disjoint validation shuffles.
"""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h352_three_rank_exact import (
    CAPACITIES, DENOMINATOR, BEST_CHARTS, census, first_card,
)


class H352ThreeRankSkeptic(unittest.TestCase):
    def test_original_exact_physical_mass_and_lexicographic_optima(self):
        expected = {
            4: (7467503568, 7939460816, 5194600544),
            5: (6257844480, 6612432240, 4714563360),
            6: (4937763000, 5436184000, 3686070000),
        }
        self.assertEqual(DENOMINATOR, 24036012000)
        for count in (4, 5, 6):
            worlds, ordered = census(count)
            self.assertGreater(worlds, 7500)
            lookup = dict(ordered)
            first, second = BEST_CHARTS[count]
            self.assertEqual(first, next(ch for ch, _ in ordered if len(ch) == 1))
            self.assertEqual(second, next(ch for ch, _ in ordered if len(ch) == 2))
            self.assertEqual(
                (lookup[first]["all3"], lookup[second]["all3"],
                 lookup[(1,)]["all3"]), expected[count])
            self.assertGreater(lookup[second]["all3"], lookup[first]["all3"])
            self.assertGreater(lookup[second]["rank3_double"],
                               lookup[first]["rank3_double"])
            self.assertLess(lookup[second]["all3"], DENOMINATOR)
            self.assertEqual(lookup[first]["rank3_triple"], 0)
            self.assertEqual(lookup[second]["rank3_triple"], 0)
            # Independent H350 first-two-rank sample space C(30,3)C(27,3).
            # Summing out all third-rank physical placements adds a
            # constant C(24,3)=2024 multiplier to that earlier census.
            prior_h350 = {4: 6285300, 5: 5353640, 6: 4449000}
            self.assertEqual(lookup[first]["first2"],
                             prior_h350[count] * 2024)
            self.assertEqual(lookup[second]["first2"],
                             prior_h350[count] * 2024)

    def test_independent_actual_original_deals_match_policy_geometry(self):
        for players in (4, 5, 6):
            best_single, best_pair = BEST_CHARTS[players]
            numerators = {ch: dict(census(players)[1])[ch]["all3"]
                          for ch in (best_single, best_pair)}
            totals = Counter()
            n = 2500
            for seed in range(n):
                physical = deal(players, Random(14252000000 + 100000*players + seed))
                self.assertEqual(tuple(map(len, physical)), CAPACITIES[players])
                self.assertEqual(Counter(v for h in physical for v in h),
                                 Counter({v: 3 for v in range(1, 11)}))
                for chart in (best_single, best_pair):
                    original = tuple(first_card(tuple(hand), seat, players, chart)
                                     for seat, hand in enumerate(physical))
                    self.assertTrue(all(value in physical[seat]
                                        for seat, value in enumerate(original)))
                    counts = Counter(original)
                    self.assertLessEqual(max(counts[r] for r in (1, 2, 3)), 2)
                    totals[chart] += int(all(counts[r] == 1 for r in (1, 2, 3)))
            for chart in (best_single, best_pair):
                observed = totals[chart] / n
                expected = numerators[chart] / DENOMINATOR
                self.assertLess(abs(observed - expected), 0.035,
                                (players, chart, observed, expected))

    def test_all_legal_rounds_private_only_and_independent_replay(self):
        for players in (4, 5, 6):
            chart = BEST_CHARTS[players][1]
            for seed in range(25):
                original = deal(players, Random(14352000000+1000*players+seed))
                def policy(hand, target, history, player, rng):
                    if not history:
                        return first_card(hand, player, players, chart)
                    return min(hand)
                won, trace = play(original, policy, Random(seed),
                                  cards_per_turn=1, trace=True)
                self.assertLessEqual(len(trace), min(CAPACITIES[players]))
                self.assertEqual(independent_replay(original, trace) > 10, won)
                for _, moves, _ in trace:
                    self.assertEqual(tuple(seat for seat, _ in moves),
                                     tuple(range(players)))
                if not won:
                    self.assertEqual(len(trace), min(CAPACITIES[players]))

    def test_invalid_hand_and_nominee_rejected(self):
        with self.assertRaises(ValueError):
            first_card((1, 2, 3), 0, 6, (2,))
        with self.assertRaises(ValueError):
            first_card((1, 2, 3, 4, 5), 6, 6, (2,))
        with self.assertRaises(ValueError):
            first_card((1, 2, 3, 4, 5), 0, 6, ())
        with self.assertRaises(ValueError):
            census(3)


if __name__ == "__main__":
    unittest.main()
