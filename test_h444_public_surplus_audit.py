"""Skeptical tests of strict public observation and conditional ordinal scoring."""
import unittest
from h444_public_surplus_audit import (STARTS, public_surplus,
                                      ordinal_within_target_auc)

class H444Tests(unittest.TestCase):
    def test_no_private_hand_or_seed_input(self):
        history = ((1, ((0,1),(1,2),(2,3),(3,4),(4,5)), 2),
                   (2, ((0,6),(1,7),(2,8),(3,9),(4,10)), 3))
        a = public_surplus(history)
        self.assertEqual(a["target"],3)
        self.assertEqual(a["spare"],16) # 8 remaining ranks, 2 extra per rank except 3..10 shown once
        self.assertEqual(a["singleton_rank_count"],0)
        self.assertEqual(public_surplus(tuple(history)), a)

    def test_public_extinction_cannot_be_hidden(self):
        h = ((1, ((0,1),(1,1),(2,1),(3,3)), 1),)
        self.assertEqual(public_surplus(h)["target"],1)
        self.assertEqual(public_surplus(h)["extinct"],1)
        with self.assertRaises(ValueError):
            public_surplus(((1, ((0,1),(1,1),(2,1),(3,1)), 1),))

    def test_within_target_ranking_and_ties(self):
        rows = [dict(target=7,spare=1,y=1),
                dict(target=7,spare=1,y=0),
                dict(target=7,spare=3,y=1),
                dict(target=8,spare=0,y=0),
                dict(target=8,spare=2,y=1)]
        x = ordinal_within_target_auc(rows,"y")
        self.assertEqual(x["pairs"],3)
        self.assertEqual(x["ties"],1)
        self.assertAlmostEqual(x["auc"],(2.5/3))
        rev=[dict(row,y=1-row["y"]) for row in rows]
        self.assertAlmostEqual(ordinal_within_target_auc(rev,"y")["auc"], 1-x["auc"])
        self.assertIsNone(ordinal_within_target_auc([dict(target=1,spare=1,y=1)],"y")["auc"])

    def test_frozen_disjoint_primary_count_seeds(self):
        groups=[set(range(start,start+300))
                for starts in STARTS.values() for start in starts]
        self.assertEqual(len(groups),6)
        self.assertEqual(len(set.union(*groups)),1800)

if __name__ == "__main__":
    unittest.main()
