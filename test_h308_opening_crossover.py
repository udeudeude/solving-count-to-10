"""Skeptical cross-feasibility checks independent of H308's reporting."""
import unittest
from collections import Counter
from random import Random

from final_round_reservation import independent_replay
from game import deal
from h303_terminal_oracle_gap import CUT, remaining_after
from h308_opening_crossover import (SIZES, STARTS, alternative, crossover_counts,
                                    paired_exact_p, summarize_one)
from standard_champions import champion_standard


class H308Skeptic(unittest.TestCase):
    def test_2x2_feasibility_partition_is_lossless(self):
        history = ((1, ((0, 3), (1, 1), (2, 2), (3, 4)), 2),)
        for bw, aw in ((False, False), (False, True), (True, False), (True, True)):
            for bf in (False, True):
                for af in (False, True):
                    if bw and not bf or aw and not af:
                        continue
                    r = {"champion": (bw, bf, not bf, history),
                         "alternative": (aw, af, not af, history)}
                    d = crossover_counts(r, 4)
                    self.assertEqual(sum(d[k] for k in
                        ("both_feasible", "champion_only_feasible",
                         "alternative_only_feasible", "neither_feasible")), 1)
                    self.assertEqual(d["either_feasible_oracle"], int(bf or af))
                    self.assertEqual(d["alternative_rescue"] - d["alternative_regression"], int(aw) - int(bw))
                    self.assertEqual(d["rescue_champion_opening_impossible"] +
                                     d["rescue_champion_opening_feasible"], d["alternative_rescue"])
                    self.assertEqual(d["regression_alternative_opening_impossible"] +
                                     d["regression_alternative_opening_feasible"], d["alternative_regression"])

    def test_no_game_wins_after_prefix_if_oracle_infeasible(self):
        for players in (4, 5, 6):
            policy, name = alternative(players)
            self.assertEqual(name, {4:"H295",5:"H302",6:"H307"}[players])
            seed = {4: 30804, 5: 30805, 6: 30806}[players]
            hands = deal(players, Random(seed))
            self.assertEqual(tuple(map(len, hands)), SIZES[players])
            self.assertEqual(Counter(v for h in hands for v in h),
                             Counter({v:3 for v in range(1, 11)}))
            outcomes = summarize_one(hands, {"champion":champion_standard(players),
                            "alternative":policy},players,True)
            for won, feasible, _missing, history in outcomes.values():
                self.assertFalse(won and not feasible)
                self.assertEqual(independent_replay(hands,history)>10,won)
                if len(history)>=CUT[players]:
                    self.assertTrue(all(len(h)<=2 for h in
                        remaining_after(hands,history[:CUT[players]])))
            counts = crossover_counts(outcomes,players)
            self.assertEqual(counts["either_feasible_oracle"],
                             int(any(o[1] for o in outcomes.values())))

    def test_frozen_starts_are_research_consumed(self):
        self.assertEqual(STARTS[4], (2304300400,2305300400))
        self.assertEqual(STARTS[5], (2304300500,2305300500))
        self.assertEqual(STARTS[6], (2406300600,2407300600))

    def test_exact_p_boundary_cases(self):
        self.assertEqual(paired_exact_p(0, 0), 1.)
        self.assertEqual(paired_exact_p(0, 1), 1.)
        self.assertEqual(paired_exact_p(0, 10), 2/1024)
        self.assertEqual(paired_exact_p(5, 5), 1.)


if __name__ == '__main__':
    unittest.main()
