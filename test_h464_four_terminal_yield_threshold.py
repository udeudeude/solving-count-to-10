"""H464 independent enumerable exact terminal-pair win identity."""
import unittest
from collections import Counter
from itertools import product
from h464_four_terminal_yield_threshold import (
    advance, suffix_unique, exact_identity, exhaustive)


class H464Tests(unittest.TestCase):
    def test_all_physically_compatible_other_rows(self):
        expected={7:(6,0),8:(42,6),9:(192,48),10:(728,243)}
        for t in range(2,11):
            z=exhaustive(t)
            self.assertEqual(z["possible_labeled_others"],998)
            self.assertEqual((z["target_wins"],z["yield_wins"]),
                             expected.get(t,(0,0)))

    def test_terminal_yield_impossible_when_four_ranks_needed(self):
        # If seat 0 yields obsolete and target<=7, 4 ranks 7..10
        # must all appear among only THREE other seats. Impossible.
        for t in range(2,8):
            self.assertEqual(exhaustive(t)["yield_rescue"],0)

    def test_constructive_eight_yield_wins_but_target_collides(self):
        z=exact_identity(8,2,(8,9,10))
        self.assertFalse(z["target_play_wins"])
        self.assertTrue(z["obsolete_yield_wins"])
        self.assertEqual(advance(8,(2,8,9,10)),11)
        self.assertEqual(advance(8,(8,8,9,10)),8)

    def test_target_and_obsolete_actions_both_admissible_always(self):
        for t in range(2,11):
            self.assertFalse(exact_identity(t,1,(t,1,1))["target_play_wins"])
            # Actor holds one obsolete 1; three other cards contain
            # only two 1s, meeting the original 3-copy cap.


if __name__=="__main__":
    unittest.main()
