"""H129 independent FOUR STANDARD promotion and frozen historical controls."""
import unittest
from random import Random
from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard, pre_h129_four
from h128_four_true_prior import CorrectedFourTeam, frozen_h110_four, plan


class H129PromotionTests(unittest.TestCase):
    def test_registry_and_frozen_reference(self):
        self.assertEqual(champion_standard(4), CorrectedFourTeam(2, "initial"))
        self.assertEqual(pre_h129_four(), frozen_h110_four())
        self.assertNotEqual(champion_standard(4), pre_h129_four())

    def test_independent_holdout_rescue_and_regression_source_traces(self):
        for seed, old, new in (
            (830400179, False, True),
            (830400178, True, False),
            (831400077, False, True),
            (831400786, True, False),
        ):
            physical = deal(4, Random(seed))
            oldwin, oldtrace = play(physical, pre_h129_four(),
                      Random(seed + 10000000), trace=True, cards_per_turn=1)
            newwin, newtrace = play(physical, champion_standard(4),
                      Random(seed + 10000000), trace=True, cards_per_turn=1)
            self.assertEqual((oldwin, newwin), (old,new), seed)
            self.assertEqual(oldtrace[:6],newtrace[:6])
            self.assertEqual((independent_replay(physical, oldtrace)>10),oldwin)
            self.assertEqual((independent_replay(physical, newtrace)>10),newwin)
            table, stats = plan(oldtrace[:6], 2, "initial")
            self.assertLessEqual(stats[0], stats[1])
            remaining=[list(h) for h in physical]
            for _t,moves,_a in oldtrace[:6]:
                for p,v in moves:remaining[p].remove(v)
            for seat in (0,1):
                pair=tuple(sorted(remaining[seat]))
                self.assertEqual(dict(newtrace[6][1])[seat],table[seat][pair])


if __name__ == "__main__":
    unittest.main()
