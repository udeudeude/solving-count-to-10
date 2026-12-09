"""Independent H326 all-count theorem and actual SIX STANDARD engine checks."""
import unittest
from collections import Counter
from random import Random
from game import deal, play
from h326_guard_geometry import verify, enumerate_stage
from h326_middle_round_pair_cert import (
    H326Opening, H326CoherentSix, h326_plan, cohort,
    check_certificate_trace, MODES, STARTS)
from h317_six_rank_firewall import H317Opening
from exact_belief import prior_play_compatible
from final_round_reservation import independent_replay


class H326SkepticalTests(unittest.TestCase):
    def test_exhaustive_forced_safe_all_4_5_6(self):
        rows = verify()
        self.assertEqual(len(rows), 58)
        self.assertEqual({r[0] for r in rows}, {4, 5, 6})
        self.assertTrue(all(r[-2] == 0 for r in rows))
        for p, round_num, owner, before, after, rescued, collisions, total in rows:
            self.assertEqual(after - before, rescued)
            self.assertEqual(collisions, 0)
            self.assertTrue(0 <= before <= after <= total)
        with self.assertRaises(ValueError):
            enumerate_stage((1, 1, 1, 1), 0)

    def test_all_original_physical_middle_rounds_and_counterfactual(self):
        for mode in MODES:
            opening = H326Opening(mode)
            for seed in range(3620060000, 3620060030):
                physical = deal(6, Random(seed))
                self.assertEqual(tuple(map(len, physical)), (5,) * 6)
                self.assertEqual(
                    Counter(x for h in physical for x in h),
                    Counter({v: 3 for v in range(1, 11)}))
                won, trace = play(physical, opening, Random(seed + 10000000),
                                  trace=True, cards_per_turn=1)
                self.assertEqual(won, independent_replay(physical, trace) > 10)
                e, c = check_certificate_trace(trace)
                self.assertLessEqual(c, e)
                old = play(physical, H317Opening("duplicate_cyclic"),
                           Random(seed + 10000000),
                           trace=True, cards_per_turn=1)[1]
                self.assertEqual(trace[0], old[0])
                self.assertTrue(all(tuple(s for s, _v in choices)
                                    == tuple(range(6))
                                    for _before, choices, _after in trace))
        for invalid in ("bad", "", "mutex"):
            with self.assertRaises(ValueError):
                H326Opening(invalid)
            with self.assertRaises(ValueError):
                H326CoherentSix(invalid)

    def test_original_prior_true_hand_eligibility(self):
        hits = 0
        for mode in MODES:
            for seed in range(3620060031, 3620060050):
                physical = deal(6, Random(seed))
                won, trace = play(physical, H326CoherentSix(mode),
                                  Random(seed + 10000000),
                                  trace=True, cards_per_turn=1)
                self.assertEqual(won, independent_replay(physical, trace) > 10)
                if len(trace) <= 3:
                    continue
                public = tuple(trace[:3])
                tables, mass, stats = h326_plan(public, mode)
                if not tables:
                    continue
                hits += 1
                self.assertTrue(0 <= stats[1] <= stats[2] <= mass)
                remaining = [list(h) for h in physical]
                for _before, moves, _after in public:
                    for seat, value in moves:
                        remaining[seat].remove(value)
                for seat, hand in enumerate(remaining):
                    own = tuple(sorted(hand))
                    self.assertTrue(prior_play_compatible(
                        H326Opening(mode), own, public, seat))
                    self.assertIn(own, tables[seat])
                    self.assertIn(tables[seat][own], own)
        self.assertGreater(hits, 0)

    def test_small_source_replayed_pairs(self):
        for mode in MODES:
            row = cohort(mode, STARTS[0], 4, audit=4)
            self.assertTrue(row["independent_original_physical_replay"])
            self.assertFalse(row["untouched_championship_holdouts_used"])
            with self.assertRaises(ValueError):
                cohort(mode, STARTS[0] + 3, 4)


if __name__ == "__main__":
    unittest.main()
