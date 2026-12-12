"""Independent H603 archival arithmetic and non-universality controls."""
import unittest
from h603_radial_mutiny_census import compute

class RadialTests(unittest.TestCase):
    def test_full_archived_radii_and_distances(self):
        data=compute()
        self.assertEqual(data["all"]["cases"],57)
        self.assertEqual((data["all"]["legal_rows"],
                          data["all"]["winning_rows"]),(1840,346))
        self.assertEqual((data["all"]["maximal_deviation_rows"],
                          data["all"]["maximal_deviation_winners"]),(75,0))
        self.assertEqual([(data[k]["cases"],data[k]["winning_rows"]) for k in
                          ("four","five","six")],[(12,93),(15,67),(30,186)])
        for variant in ("four","five","six"):
            bins=data[variant]["radial"]
            self.assertEqual(sum(r["possible"] for r in bins),
                             data[variant]["legal_rows"])
            self.assertEqual(sum(r["winning"] for r in bins),
                             data[variant]["winning_rows"])
            self.assertEqual(bins[0]["changed_players"],0)
            self.assertEqual(bins[0]["winning"],0)
            self.assertEqual(bins[-1]["winning"],0)
            self.assertGreater(bins[1]["winning"],0)

    def test_maximum_departure_failure_is_not_universal_math(self):
        # Tiny independent two-seat simultaneous uniqueness example:
        # target 1; champion (1,1) does not count; switching BOTH
        # to (1,2) isn't full departure but switching BOTH from
        # champion (2,2) to (1,3) advances through 1 (one of each).
        # Therefore universal claims about farthest-action impossibility
        # cannot follow merely from Hamming distance.
        from collections import Counter
        before=(2,2)
        after=(1,3)
        self.assertTrue(all(x!=y for x,y in zip(before,after)))
        self.assertEqual(Counter(before)[1],0)
        self.assertEqual(Counter(after)[1],1)

if __name__=="__main__":
    unittest.main()
