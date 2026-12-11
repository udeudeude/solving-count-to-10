"""H458 source-independent elementary checks and archival integrity."""
import json
from pathlib import Path
import unittest

from h458_intervention_collision_forensics import (
    FILES, MODES, bits, classify
)


class H458Tests(unittest.TestCase):
    def test_last_round_cancellation_exact(self):
        # Initial target 8, incumbent singleton 8/9/10 wins at row end.
        old = {0: 8, 1: 9, 2: 10, 3: 2}
        new = dict(old, **{3: 8})
        c = classify(old, new, 8)
        self.assertEqual((c["before"], c["after"], c["type"]),
                         (1, 2, "destroyed_singleton"))
        def advance(row):
            from collections import Counter
            counts = Counter(row.values())
            t = 8
            while counts[t] == 1:
                t += 1
            return t
        self.assertEqual(advance(old), 11)
        self.assertEqual(advance(new), 8)

    def test_creating_a_singleton_not_necessarily_a_win(self):
        old = {0: 7, 1: 9, 2: 10, 3: 2}
        new = dict(old, **{3: 8})
        self.assertEqual(classify(old, new, 8)["type"], "created_singleton")

    def test_multiple_injections_can_destroy_singleton(self):
        old = {0: 8, 1: 9, 2: 3, 3: 2}
        new = {0: 8, 1: 9, 2: 8, 3: 8}
        self.assertEqual(classify(old, new, 8)["after"], 3)

    def test_nonobsolete_override_rejected(self):
        with self.assertRaises(AssertionError):
            classify({0: 8, 1: 9, 2: 10, 3: 7},
                     {0: 8, 1: 8, 2: 10, 3: 7}, 8)

    def test_all_original_source_byte_vectors_well_formed(self):
        seeds = []
        for trial, filename in FILES.items():
            j = json.loads(Path(filename).read_text())
            self.assertEqual(j["experiment"], trial)
            for b in j["blocks"]:
                self.assertEqual(b["games"], 300)
                seeds.append(set(range(b["start"], b["start"] + 300)))
                f = b["flags_hex"]
                champion = bits(f["champion"], 300)
                self.assertEqual(sum(champion), b["wins"]["champion"])
                for mode in MODES[trial]:
                    outcomes = bits(f[mode], 300)
                    changed = bits(f[mode + "_changed"], 300)
                    self.assertEqual(sum(outcomes), b["wins"][mode])
                    for i in range(300):
                        if not changed[i]:
                            self.assertEqual(outcomes[i], champion[i])
        self.assertEqual(len(seeds), 12)
        self.assertEqual(len(set.union(*seeds)), 3600)


if __name__ == "__main__":
    unittest.main()
