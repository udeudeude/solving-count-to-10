"""Independent original-slot pair enumeration, NOT weighted-cut formula."""
import unittest
from itertools import combinations
from h613_public_parity_prior_gap import exact, capacities, h609_parity


def brute(n, source, mask):
    positions = []
    for seat, num in enumerate(capacities(n, source)):
        positions += [seat] * num
    assert len(positions) == 29
    count = 0
    for a, b in combinations(positions, 2):
        if a == b or ((mask >> a) & 1) != ((mask >> b) & 1):
            count += 1
    return count


class ExactOriginalSlotTests(unittest.TestCase):
    def test_exhaust_original_physical_pair_universe_all_counts_sources(self):
        for n in (4, 5, 6):
            for source in range(n):
                for target in (1, 2, 3, 10):
                    result = exact(n, source, target)
                    parity = h609_parity(n, target)
                    self.assertEqual(result["baseline"], brute(n, source, parity))
                    self.assertEqual(result["maximum"], max(
                        brute(n, source, mask) for mask in range(1 << n)))
                    self.assertEqual(result["gap"],
                                     result["maximum"] - result["baseline"])
                    self.assertEqual(result["denominator"], 406)

    def test_gap_only_five_selected_sources(self):
        for n in (4, 6):
            for s in range(n):
                self.assertEqual(exact(n, s, 7)["gap"], 0)
        self.assertEqual([exact(5, s, 7)["gap"] for s in range(5)],
                         [0, 6, 0, 6, 0])
        # Source seat is equiprobable in the UNCONDITIONED random-exposure model:
        # expected improvement = (6+6)/(5*406) = 0.00591133.
        self.assertAlmostEqual(sum(exact(5, s, 7)["gap"] for s in range(5))
                               / (5 * 406), 12/2030)

    def test_out_of_scope_rejected(self):
        with self.assertRaises(ValueError):
            capacities(3, 0)
        with self.assertRaises(ValueError):
            exact(5, 0, 11)


if __name__ == "__main__":
    unittest.main()
