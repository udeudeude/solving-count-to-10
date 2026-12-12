"""H576 independent original one-card engine and adversarial certificate tests."""
import unittest
from collections import Counter
from fractions import Fraction
from itertools import islice
from math import factorial
from random import Random

from game import deal, play
from h575_six_exchange_pair_flow import matchings, cuts_for
from h576_seven_swap_edge_coloring import (
    GRAPHS, sources, permitted_rows, construct, inverse_count, census)


def original_engine_replay(hands, rows):
    assert Counter(x for h in hands for x in h) == Counter(
        {x: 3 for x in range(1, 11)})
    assert len(rows) == 6 and all(len(set(row)) == 5 for row in rows)
    starting = tuple(Counter(h) for h in hands)

    def hindsight_only(hand, target, history, player, rng):
        card = rows[len(history)][player]
        assert card in hand
        return card

    won, transcript = play(hands, hindsight_only, Random(576), trace=True,
                           cards_per_turn=1)
    assert won and transcript[-1][2] == 11
    assert len(transcript) <= 6
    assert tuple(Counter(h) for h in hands) == starting
    return transcript


class H576Skeptics(unittest.TestCase):
    def test_original_four_five_six_one_card_rules(self):
        for players, sizes in ((4, (8, 8, 7, 7)),
                               (5, (6, 6, 6, 6, 6)),
                               (6, (5, 5, 5, 5, 5, 5))):
            hands = deal(players, Random(576 + players))
            self.assertEqual(tuple(map(len, hands)), sizes)
            self.assertEqual(Counter(x for h in hands for x in h),
                             Counter({x: 3 for x in range(1, 11)}))
            _, history = play(
                hands, lambda h, target, history, seat, rng: min(h),
                Random(576), trace=True, cards_per_turn=1)
            self.assertLessEqual(len(history), {4: 7, 5: 6, 6: 5}[players])
            self.assertTrue(all(len(row) == players for _, row, _ in history))

    def test_all_30_seven_edge_graphs_and_127_subgraphs(self):
        self.assertEqual(len(GRAPHS), 30)
        for graph in GRAPHS:
            self.assertEqual(sorted(Counter(v for e in graph for v in e).values()),
                             [2, 3, 3, 3, 3])
            for mask in range(1, 128):
                subgraph = [graph[i] for i in range(7) if mask & (1 << i)]
                self.assertTrue(any(
                    sum(bool(set(e) & set(f))
                        for f in subgraph if f != e) <= 3
                    for e in subgraph))

    def test_all_945_original_monopoly_counting_cuts(self):
        parents = list(matchings())
        self.assertEqual(len(parents), 945)
        for parent in parents:
            cuts = cuts_for(parent)
            self.assertEqual(len(cuts), 5)
            self.assertTrue(all(any(a <= c < b for c in cuts)
                                for a, b in parent))
            self.assertEqual({sum(r > cut for cut in cuts)
                              for r in range(1, 11)}, set(range(6)))

    def test_full_77760_inverse_census(self):
        result = census()
        self.assertEqual(result["possible_parent_histogram"],
                         {1: 39360, 2: 30720, 4: 1920, 6: 5760})
        self.assertEqual(result["new_rank_hand_matrices"], 6368544000)
        self.assertEqual(result["new_distinct_winnable_physical_deals"],
                         6016898474496000)
        self.assertEqual(result["cumulative_proved_physical_deals"],
                         6586222589465400)
        sample_space = factorial(30) // factorial(6)**5
        self.assertEqual(Fraction(result["exact_lower_bound_fraction"]),
                         Fraction(6586222589465400, sample_space))

    def test_all_graphs_adversarial_parent_game_replay(self):
        parent = ((1, 2), (3, 4), (5, 6), (7, 8), (9, 10))
        seen = set()
        multiplicities = Counter()
        for graph in GRAPHS:
            for j, swaps in enumerate(sources(graph, parent)):
                if j % 17:
                    continue
                hands, rows, times = construct(parent, swaps)
                key = tuple(tuple(sorted(h)) for h in hands)
                self.assertNotIn(key, seen)
                seen.add(key)
                multiplicities[len(set(times))] += 1
                self.assertEqual(tuple(map(len, hands)), (6,) * 5)
                original_engine_replay(hands, rows)
        self.assertGreater(len(seen), 4500)
        self.assertTrue(set(multiplicities).issubset({3, 4, 5, 6}))

    def test_fresh_original_parent_full_game_and_appointment_checks(self):
        rng = Random(2076122026)
        parents = list(matchings())
        for _ in range(1500):
            parent = rng.choice(parents)
            graph = rng.choice(GRAPHS)
            swaps = next(islice(sources(graph, parent),
                                rng.randrange(2592), None))
            hands, rows, colors = construct(parent, swaps)
            self.assertGreaterEqual(inverse_count(hands), 1)
            original_engine_replay(hands, rows)
            allowed, _ = permitted_rows(parent, swaps, cuts_for(parent))
            for i, c in enumerate(colors):
                self.assertIn(c, allowed[i])
                for j in range(i):
                    if set(graph[i]) & set(graph[j]):
                        self.assertNotEqual(c, colors[j])

    def test_bad_sources_and_graphs_rejected(self):
        parent = ((1, 2), (3, 4), (5, 6), (7, 8), (9, 10))
        swaps = list(next(sources(GRAPHS[0], parent)))
        u, v, x, y = swaps[0]
        swaps[0] = (u, v, 10, y)
        with self.assertRaises(AssertionError):
            construct(parent, swaps)
        swaps = list(next(sources(GRAPHS[0], parent)))
        swaps[0] = swaps[1]
        with self.assertRaises(AssertionError):
            construct(parent, swaps)


if __name__ == "__main__":
    unittest.main()
