"""Independent skeptical checks for H233 retrospective three-round atlas."""
import unittest
from collections import Counter
from itertools import product
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h233_three_round_repair_atlas import (
    CUT3, SIZES, LAST3, STARTS, COUNT, cohort, consume, independent_advance,
    three_round_atlas)


def slow_advance(target, joint):
    counts = [joint.count(rank) for rank in range(1,11)]
    while target <= 10 and counts[target-1] == 1:
        target += 1
    return target


def brute_three(target, hands, rounds=3):
    """Completely independent full-tree simulator, no two-round oracle reuse."""
    if target > 10:
        return True
    if rounds == 0 or not any(hands):
        return False
    choices = [sorted(set(h)) if h else (None,) for h in hands]
    for joint in product(*choices):
        after = slow_advance(target, tuple(v for v in joint if v is not None))
        if after > 10:
            return True
        tails = []
        for hand, value in zip(hands, joint):
            remaining = list(hand)
            if value is not None:
                remaining.remove(value)
            tails.append(tuple(remaining))
        if brute_three(after, tuple(tails), rounds-1):
            return True
    return False


class H233Skeptic(unittest.TestCase):
    def test_original_rules_and_independent_source_replay(self):
        for players in (4,5,6):
            hands = deal(players, Random(1653500000+players))
            self.assertEqual(tuple(map(len,hands)), SIZES[players])
            self.assertEqual(Counter(v for h in hands for v in h),
                             Counter({v:3 for v in range(1,11)}))
            won, trace = play(hands, champion_standard(players),
                              Random(1), trace=True, cards_per_turn=1)
            self.assertEqual(independent_replay(hands,trace)>10, won)
            for r, (before,moves,after) in enumerate(trace):
                self.assertEqual(tuple(s for s,_v in moves),
                                 tuple(s for s, h in enumerate(hands)
                                       if len(h)>r))
                self.assertEqual(independent_advance(before,
                    (v for _s,v in moves)),after)

    def test_constructed_early_coordination_witness(self):
        # One seat holds three consecutive indispensable ranks, hence needs
        # all three rounds. Discarding its 9 in round one is irreversible.
        residual = ((7,8,9),(10,1,1),(1,1),(1,1))
        baseline=(9,1,1,1)
        a=three_round_atlas(7,residual,baseline)
        self.assertTrue(a["possible"])
        self.assertEqual(a["minimum_first_seats_to_change"],1)
        self.assertGreater(a["viable_first"],0)
        self.assertFalse(brute_three(
            independent_advance(7, baseline),consume(residual,baseline),2))
        self.assertTrue(brute_three(7,residual,3))

    def test_independent_full_tree_enumeration(self):
        rng=Random(1653500017)
        for players in (4,5,6):
            for trial in range(14):
                residual=tuple(tuple(rng.randint(1,10) for _ in range(n))
                               for n in LAST3[players])
                target=rng.randint(6,10)
                observed=three_round_atlas(target,residual)
                expected=brute_three(target,residual)
                self.assertEqual(observed["possible"],expected,
                                 (players,target,residual))
                choices=tuple(tuple(sorted(set(h))) for h in residual)
                self.assertEqual(observed["all_first"],
                                 __import__("math").prod(map(len,choices)))
                self.assertLessEqual(observed["viable_first"],
                                     observed["all_first"])

    def test_invalid_and_registered_cohorts(self):
        self.assertEqual(CUT3,{4:5,5:3,6:2})
        self.assertEqual(COUNT,{4:250,5:250,6:120})
        for players in (4,5,6):
            self.assertEqual(len(STARTS[players]),2)
            with self.assertRaises(ValueError):
                cohort(players,1641500000,2)
            with self.assertRaises(ValueError):
                cohort(players,STARTS[players][0],COUNT[players]+1)
        with self.assertRaises(ValueError):
            three_round_atlas(8,((8,9),)*3)
        with self.assertRaises(ValueError):
            consume(((7,8),), (9,))
        with self.assertRaises(ValueError):
            three_round_atlas(8,((7,),)*4,(9,)*4)

    def test_true_champion_cohort_audits(self):
        # Actual physical hands are read only AFTER completed live play.
        for players in (4,5,6):
            stats=cohort(players,STARTS[players][0],2)
            self.assertEqual(stats["games"],2)
            self.assertLessEqual(stats["actual_wins"],stats["oracle_two_wins"])
            self.assertLessEqual(stats["oracle_two_wins"],stats["oracle_three_wins"])


if __name__ == "__main__":
    unittest.main()
