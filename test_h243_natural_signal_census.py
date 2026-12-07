"""Independent skeptical checks of H243 observational channel certificates."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h243_natural_signal_census import (
    SIZES, STARTS, advance, cohort, inspect_game, private_monopolies,
    residual_at, reversible_swap,
)


class NaturalSignalTests(unittest.TestCase):
    def test_original_one_card_engine_each_priority_count(self):
        for n in (4,5,6):
            for k in range(8):
                hands=deal(n,Random(2431000+n*100+k))
                self.assertEqual(tuple(map(len,hands)),SIZES[n])
                self.assertEqual(Counter(v for h in hands for v in h),
                                 Counter({v:3 for v in range(1,11)}))
                won,trace=play(hands,champion_standard(n),
                               Random(k+10000),trace=True,cards_per_turn=1)
                self.assertEqual(won,independent_replay(hands,trace)>10)
                stats,flags=inspect_game(n,hands,trace,won)
                self.assertEqual(stats["games"],1)
                self.assertEqual(stats["actual_wins"],int(won))
                self.assertLessEqual(stats["reversible_swap_slots"],
                                     stats["one_round_alternatives"])
                self.assertEqual("candidate" in flags,
                                 bool(stats["games_with_candidate"]))

    def test_exact_two_round_obsolete_permutation(self):
        trace=((8,((0,2),(1,3),(2,4),(3,5)),8),
               (8,((0,6),(1,1),(2,3),(3,4)),8))
        self.assertTrue(reversible_swap(trace,0,0))
        self.assertTrue(reversible_swap(trace,0,1))\n        self.assertTrue(reversible_swap(trace,0,2))\n        self.assertTrue(reversible_swap(trace,0,3))

    def test_swap_rejects_useful_second_card_and_terminal_inactivity(self):
        trace=((8,((0,2),(1,3),(2,4),(3,5)),8),
               (8,((0,8),(1,1)),9))
        self.assertFalse(reversible_swap(trace,0,0))
        self.assertFalse(reversible_swap(trace,0,2))
        self.assertFalse(reversible_swap(trace,1,0))
        self.assertEqual(advance(8,(8,1)),9)

    def test_original_public_monopoly_is_own_hand_computable(self):
        spent=Counter({10:2,9:1})
        self.assertIn(10,private_monopolies((10,2,3),spent,8))
        self.assertNotIn(9,private_monopolies((9,2,3),spent,8))
        self.assertNotIn(10,private_monopolies((8,7),spent,8))
        self.assertEqual(private_monopolies((1,2),spent,8),())

    def test_residual_uses_only_attributed_plays(self):
        hands=((1,5,7),(2,3,9),(4,8,10),(2,3,6))
        prefix=((1,((0,5),(1,3),(2,4),(3,2)),2),)
        self.assertEqual(residual_at(hands,prefix),
                         ((1,7),(2,9),(8,10),(3,6)))
        self.assertEqual(hands[0],(1,5,7))

    def test_precommitted_short_debug_cohorts(self):
        for n in (4,5,6):
            a=cohort(n,STARTS[n][0],2)
            self.assertEqual(a["games"],2)
            self.assertEqual(a["counts"]["games"],2)
            with self.assertRaises(ValueError):
                cohort(n,STARTS[n][0]+100,2)


if __name__=="__main__":
    unittest.main()
