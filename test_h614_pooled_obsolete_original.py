"""H614 independent adversarial original physical and private-information checks."""
import unittest
from collections import Counter
from random import Random
from game import deal, play
from final_round_reservation import independent_replay
from h611_weighted_holder_atlas import CAP, STARTS
from h614_pooled_obsolete_original import BLOCKS, ObsoleteOnlyGlobal, study

class H614Skeptics(unittest.TestCase):
    def test_disjoint_frozen_seeds(self):
        for n in (4, 5, 6):
            prior = set(range(STARTS[n][0], STARTS[n][0] + 200))
            a, b = (set(range(s, s+200)) for s in BLOCKS[n])
            self.assertFalse(prior & a or prior & b or a & b)

    def test_private_certificate_and_obsolete_future_gate(self):
        for n in (5, 6):
            history = tuple((7, tuple((s, 7 if r == 0 and s == 0 else 10)
                                      for s in range(n)), 7)
                            for r in range(CAP[n] - 2))
            p = ObsoleteOnlyGlobal(n, 0)
            p.base = lambda hand, target, history, seat, rng: target
            self.assertEqual(p((7, 9), 7, history, 1, Random(0)), 7)
            self.assertEqual(p((7, 2), 7, history, 1, Random(0)), 2)
            self.assertEqual(p((7, 7, 9), 7, history, 1, Random(0)), 7)
            self.assertEqual(p((7, 9), 7, (), 1, Random(0)), 7)
            q = ObsoleteOnlyGlobal(n, 2)
            q.base = lambda hand, target, history, seat, rng: 2
            self.assertEqual(q((7, 2), 7, history, 1, Random(0)), 7)
        with self.assertRaises(ValueError):
            ObsoleteOnlyGlobal(4, 1)

    def test_live_cards_and_independent_original_replay(self):
        for n in (5, 6):
            seed = BLOCKS[n][0]
            original = deal(n, Random(seed))
            won, trace = play(original, ObsoleteOnlyGlobal(n, 0),
                              Random(seed+10000000), trace=True)
            self.assertEqual((independent_replay(original, trace) > 10), won)
            self.assertLessEqual(len(trace), CAP[n])
            self.assertEqual(Counter(x for h in original for x in h),
                             Counter({v: 3 for v in range(1, 11)}))
            for before, row, after in trace:
                self.assertEqual(tuple(s for s, v in row), tuple(range(n)))

    def test_full_deal_smoke_each_primary_count(self):
        for n in (4, 5, 6):
            out = study(n, games=2, block=0)
            block = out["tested_blocks"][0]
            self.assertEqual(block["n_deals"], 2)
            self.assertEqual(block["full_game"] is None, n == 4)
            if n != 4:
                self.assertTrue(block["full_game"]["independent_physical_replay"])
                self.assertEqual(block["champion_observation_wins"],
                                 block["full_game"]["wins"]["champion"])

if __name__ == "__main__":
    unittest.main()
