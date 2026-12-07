"""H229 skeptical checks: original deck, private certainty, no prior leak."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h134_prefix_ceiling_standard import CUT
from h229_private_monopoly_opening import (
    STARTS, SIZES, H229Opening, h229_selection, opening_certificate, cohort)
from standard_champions import champion_standard


class H229Skeptic(unittest.TestCase):
    def test_private_monopoly_is_a_certificate_not_a_guess(self):
        public = ((1, ((0,6),(1,1),(2,3),(3,4)),2),)
        # One public six is gone, the same seat holds both surviving sixes.
        own = (6,6,1,9)
        self.assertEqual(h229_selection(own,2,public,6,4,
                         "monopoly_obsolete"),1)
        self.assertEqual(h229_selection(own,2,public,6,4,
                         "two_copy_obsolete"),1)
        # Holding one six is not proof of monopoly while two survive.
        single = (6,1,9)
        self.assertEqual(h229_selection(single,2,public,6,4,
                         "monopoly_obsolete"),6)
        self.assertEqual(h229_selection(single,2,public,6,4,
                         "two_copy_obsolete"),1)
        # The needed current rank is never vetoed.
        self.assertEqual(h229_selection(own,6,public,6,4,
                         "monopoly_obsolete"),6)

    def test_far_future_capacity_sharp_boundary(self):
        public = ((1, ((0,1),(1,5),(2,6),(3,7)),2),)
        own=(1,6,7,8)
        self.assertEqual(h229_selection(own,2,public,6,4,
                         "far_future_obsolete"),1) # 6 >= 2+4
        self.assertEqual(h229_selection(own,2,public,7,4,
                         "far_future_obsolete"),1)
        self.assertEqual(h229_selection(own,2,public,7,6,
                         "far_future_obsolete"),7) # 7 < 2+6
        # Any held card can be selected, not a fictitious public copy.
        self.assertRaises(ValueError,h229_selection,own,2,public,10,4,
                          "monopoly_obsolete")

    def test_monopoly_surplus_no_unsafe_extra_monopoly(self):
        public=((1,((0,6),(1,1),(2,3),(3,4)),2),)
        self.assertEqual(h229_selection((6,6,9,9),2,public,6,4,
                         "monopoly_surplus"),9)
        self.assertEqual(h229_selection((6,6),2,public,6,4,
                         "monopoly_surplus"),6)
        # A future rank with all remaining copies in the own hand is
        # deliberately excluded from the list of alternatives.

    def test_original_rules_source_replay_each_count(self):
        for p in (4,5,6):
            self.assertEqual(tuple(map(len,deal(p,Random(1)))),SIZES[p])
            self.assertRaises(ValueError,H229Opening,p,"unknown")
            for k in range(3):
                seed=1603600000+100*p+k
                physical=deal(p,Random(seed))
                for policy in (champion_standard(p), *(
                        H229Opening(p,m) for m in (
                            "monopoly_obsolete","monopoly_surplus",
                            "two_copy_obsolete","far_future_obsolete"))):
                    possible,dead,early,opening=opening_certificate(
                        p,physical,policy)
                    self.assertFalse(bool(possible) and bool(dead))
                    won,full=play(physical,policy,Random(seed+10000000),
                                  trace=True,cards_per_turn=1)
                    self.assertEqual(full[:len(opening)],opening)
                    self.assertEqual(won,independent_replay(physical,full)>10)
                    self.assertTrue(not won or bool(possible))
                    self.assertLessEqual(len(opening),CUT[p])
                    for r,(_before,moves,_after) in enumerate(full):
                        self.assertEqual(tuple(s for s,_v in moves),
                                         tuple(s for s,h in enumerate(physical)
                                               if len(h)>r))
                    self.assertEqual(Counter(x for h in physical for x in h),
                                     Counter({v:3 for v in range(1,11)}))

    def test_seeds_held_separate(self):
        self.assertEqual(STARTS[4],(1601400000,1602400000))
        self.assertEqual(STARTS[5],(1601500000,1602500000))
        self.assertEqual(STARTS[6],(1601600000,1602600000))
        self.assertRaises(ValueError,cohort,6,1591600000,2)
        self.assertRaises(ValueError,cohort,4,STARTS[4][0],COUNT_PLUS_ONE)


COUNT_PLUS_ONE = 1501

if __name__=="__main__":
    unittest.main()
