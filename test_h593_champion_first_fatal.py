"""Independent H593 skepticism about original game and oracle monotonicity."""
import unittest
from collections import Counter
from random import Random
from game import deal, play
from standard_champions import champion_standard
from h589_exact_private_failure_oracle import exact_suffix, brute_tiny, advance
from h593_champion_first_fatal import (CAP, LENGTHS, remaining_state,
    first_fatal, first_public_death, publicly_missing, single_seat_repairs)


class H593Tests(unittest.TestCase):
    def test_small_world_independent_brute(self):
        cases = [(((1, 2), (1, 3)), 1, 1, 3),
                 (((1, 2), (1, 3)), 1, 2, 3),
                 (((1, 1), (2, 3)), 1, 2, 3),
                 (((1, 2), (2, 3)), 1, 2, 3)]
        for hands, target, rounds, top in cases:
            self.assertEqual(exact_suffix(hands, target, rounds, top) is not None,
                             brute_tiny(hands, target, rounds, top))

    def test_original_rules_and_public_card_conservation(self):
        for players in (4,5,6):
            physical = deal(players, Random(59300+players))
            self.assertEqual(tuple(map(len,physical)), LENGTHS[players])
            self.assertEqual(Counter(v for h in physical for v in h),
                             Counter({v:3 for v in range(1,11)}))
            win, trace = play(physical,champion_standard(players),
                              Random(733+players),cards_per_turn=1,trace=True)
            self.assertTrue(win or len(trace)==CAP[players])
            self.assertLessEqual(len(trace), CAP[players])
            self.assertTrue(all(tuple(s for s,_ in moves)==tuple(range(players))
                                for _t,moves,_a in trace))
            self.assertTrue(all(len(moves)==players for _,moves,_ in trace))
            if not win:
                info = first_fatal(physical,trace,verify=False)
                self.assertTrue(1<=info["round"]<=CAP[players])
                self.assertTrue(first_public_death(trace) is None or
                    info["round"] <= first_public_death(trace))

    def test_progress_and_public_missing(self):
        public=((1, ((0,1),(1,3),(2,3),(3,3)), 2),)
        self.assertEqual(publicly_missing(public,2),(3,))
        self.assertEqual(advance(1,(1,3,3,3)),2)
        self.assertEqual(advance(2,(2,4,5,6)),3)


if __name__ == "__main__":
    unittest.main()
