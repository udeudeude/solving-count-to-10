"""Independent H571 physical-game skeptical checks, not oracle-policy trials."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from random import Random
import unittest

from game import play
from h571_five_star_swap_closure import (
    matchings, star_schedule, count_new_classes, run_skeptical_development,
)


def independent_real_game_replay(cert):
    hands = cert['hands']
    rows = cert['rows']
    assert len(hands) == 5 and all(len(h) == 6 for h in hands)
    assert Counter(v for hand in hands for v in hand) == Counter(
        {r: 3 for r in range(1, 11)})
    assert len(rows) == 6
    assert len(set(cert['exchange_rows'])) == len(cert['exchange_rows'])

    def oracle(hand, target, history, player, rng):
        card = rows[len(history)][player]
        assert card in hand
        return card

    victory, trace = play(hands, oracle, Random(571), trace=True,
                          cards_per_turn=1)
    assert victory and 1 <= len(trace) <= 6
    for before, choices, after in trace:
        assert len(choices) == 5
        assert set(seat for seat, rank in choices) == set(range(5))
        assert len(set(rank for seat, rank in choices)) == 5
        assert after >= before
    return victory


class H571StarSwap(unittest.TestCase):
    def test_exact_physical_probability_and_disjoint_new_classes(self):
        result = count_new_classes()
        self.assertEqual(result['exact_union_probability'],
                         '209435/1098985223336')
        self.assertEqual(result['disjoint_proved_union_physical_deals'],
                         261249219000)
        self.assertEqual(result['new_star_swapped_winnable_deals'],
                         215305776000)
        self.assertEqual(Fraction(result['exact_union_probability']),
                         Fraction(261249219000, 1370874167589326400))
        self.assertEqual(
            [result['classes'][x]['rank_hand_matrices'] for x in
             ('two_same', 'two_distinct', 'three_two_one', 'four_two_two')],
            [27216000, 27216000, 108864000, 54432000])

    def test_every_distinct_numerical_shape_on_extreme_parent(self):
        # Exhaustively cover all 1,920 single-parent star schemes.
        pairs = ((1, 2), (3, 4), (5, 6), (7, 8), (9, 10))
        seen = set()
        shape_counts = Counter()
        for center in range(5):
            others = [s for s in range(5) if s != center]
            for k in (2, 3, 4):
                for leaves in combinations(others, k):
                    for xs in product(pairs[center], repeat=k):
                        if max(Counter(xs).values()) > 2:
                            continue
                        for ys in product(*(pairs[leaf] for leaf in leaves)):
                            cert = star_schedule(pairs, center, leaves, xs, ys)
                            shape = tuple(sorted(Counter(cert['hands'][center]).values(),
                                                 reverse=True))
                            if k == 2:
                                label = 'two_same' if xs[0] == xs[1] else 'two_distinct'
                            elif k == 3:
                                label = 'three_two_one'
                            else:
                                label = 'four_two_two'
                            self.assertEqual(shape, {
                                'two_same': (3, 1, 1, 1),
                                'two_distinct': (2, 2, 1, 1),
                                'three_two_one': (2, 1, 1, 1, 1),
                                'four_two_two': (1, 1, 1, 1, 1, 1),
                            }[label])
                            self.assertNotIn(cert['hands'], seen)
                            seen.add(cert['hands'])
                            independent_real_game_replay(cert)
                            shape_counts[label] += 1
        self.assertEqual(shape_counts, {
            'two_same': 240, 'two_distinct': 240,
            'three_two_one': 960, 'four_two_two': 480,
        })
        self.assertEqual(len(seen), 1920)

    def test_all_945_parent_pairings_alternate_mathematical_checks(self):
        self.assertEqual(run_skeptical_development()['physical_winning_certificates'],
                         18900)

    def test_adversarial_time_collision_and_two_of_each_center_rank(self):
        pairs = ((1, 10), (2, 9), (3, 8), (4, 7), (5, 6))
        for center in range(5):
            others = tuple(s for s in range(5) if s != center)
            xs = (pairs[center][0], pairs[center][1],
                  pairs[center][0], pairs[center][1])
            for ys in product(*(pairs[s] for s in others)):
                cert = star_schedule(pairs, center, others, xs, ys)
                independent_real_game_replay(cert)


if __name__ == '__main__':
    unittest.main()
