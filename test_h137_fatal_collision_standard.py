"""Independent skeptical tests for offline-only H137 death anatomy."""
import unittest
from collections import Counter
from itertools import combinations, product
from random import Random

from game import deal, play
from h134_prefix_ceiling_standard import CUT, advance, common_prefix, omniscient_two_rounds
from h137_fatal_collision_standard import (
    beginning_hands, cohort, first_fatal_round, intervention_degree, public_death)
from standard_champions import pre_h160_standard, pre_h141_five


def independent_degree(initial, history):
    fatal = first_fatal_round(history)
    if fatal is None:
        return None
    idx, _death = fatal
    before, original, _after = history[idx]
    remaining = [list(h) for h in initial]
    seen = Counter()
    for _start, moves, _finish in history[:idx]:
        for p,v in moves:
            seen[v] += 1
            remaining[p].remove(v)
    selected = dict(original)
    for k in (1, 2):
        for seats in combinations(selected, k):
            options = [sorted(set(remaining[seat]) - {selected[seat]}) for seat in seats]
            for values in product(*options):
                changed = dict(zip(seats, values))
                plays = tuple((s, changed.get(s, v)) for s, v in original)
                new_target = advance(before, [v for _s,v in plays])
                by_rank = seen + Counter(v for _s,v in plays)
                if all(by_rank[v] < 3 for v in range(new_target, 11)):
                    return k
    return 3


class H137OriginalSourceTests(unittest.TestCase):
    def test_source_deck_and_simultaneous_cutoff_for_4_5_6(self):
        for players in (4,5,6):
            for seed in range(8):
                physical = deal(players, Random(870000000+players*1000+seed))
                target,prefix,residual = common_prefix(
                    physical, players, 870000000+players*1000+seed)
                self.assertEqual(len(physical), players)
                if players == 4:
                    self.assertEqual(tuple(map(len,physical)), (8,8,7,7))
                else:
                    self.assertEqual(tuple(map(len,physical)), (30//players,)*players)
                # Exact original-source simulator on the same physical deal.
                actual, trace = play(
                    physical, (pre_h141_five() if players==5 else pre_h160_standard(players)),
                    Random(870000000+players*1000+seed+10000000),
                    cards_per_turn=1, trace=True)
                self.assertEqual(trace[:len(prefix)], prefix)
                self.assertEqual(actual, trace[-1][2]>10 if trace else False)
                if target <= 10:
                    self.assertEqual(len(prefix), CUT[players])
                    self.assertLessEqual(max(map(len,residual)), 2)
                for i, (_before,moves,_after) in enumerate(prefix):
                    reconstructed = beginning_hands(physical,prefix,i)
                    for seat,v in moves:
                        self.assertIn(v, reconstructed[seat])
                    self.assertEqual(tuple(seat for seat,_v in moves),
                                     tuple(seat for seat,h in enumerate(reconstructed) if h))

    def test_synthetic_single_double_triple_contributors(self):
        for prior, moves, expected in (
            (Counter({5:2}), ((0,5),(1,2)), (5,)),
            (Counter({5:1}), ((0,5),(1,5)), (5,)),
            (Counter(), ((0,5),(1,5),(2,5)), (5,)),
        ):
            new_target,dead = public_death(1, prior, moves)
            self.assertEqual(new_target, 1)
            self.assertEqual(dead, expected)
        # The target advances before future-death is checked.
        target, dead = public_death(4, Counter({4:2}),
                                     ((0,4),(1,5),(2,6),(3,7)))
        self.assertEqual(target, 8)
        self.assertEqual(dead, ())

    def test_exact_independent_counterfactual_enumeration(self):
        for players in (4,5,6):
            for i in range(22):
                seed=877000000 + players*1000 + i
                initial=deal(players, Random(seed))
                _target, prefix, residual=common_prefix(initial, players, seed)
                result=intervention_degree(initial,prefix)
                brute=independent_degree(initial,prefix)
                self.assertEqual(None if result is None else result[0],brute)
                if result is not None:
                    i_round, fatal=first_fatal_round(prefix)
                    self.assertGreaterEqual(len(fatal),1)
                    # Any fatal public death already excludes terminal victory.
                    self.assertFalse(omniscient_two_rounds(
                        _target,residual))
                    if result[0] < 3:
                        self.assertTrue(result[2]>0)

    def test_invalid_primary_variant_and_sample_rejected(self):
        with self.assertRaises(ValueError):
            cohort(3, 870000000, 4, audit=0)
        with self.assertRaises(ValueError):
            cohort(4, 870000000, 1, audit=0)
        with self.assertRaises(ValueError):
            cohort(6, 870000000, 3, audit=4)


if __name__=="__main__":
    unittest.main()
