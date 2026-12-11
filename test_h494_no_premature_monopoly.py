"""H494 independent exhaustive extinction theorem for original ranks 1..10."""
import unittest
from collections import Counter


def advance(first, played):
    counts=Counter(played)
    target=first
    while target<=10 and counts[target]==1:
        target+=1
    return target


class H494Tests(unittest.TestCase):
    def test_all_future_singleton_sets_cannot_skip_extinct_rank(self):
        exhaustive=0
        for extinct in range(1,11):
            other=[r for r in range(1,11) if r!=extinct]
            for start in range(1,extinct+1):
                for mask in range(1<<len(other)):
                    singleton={r for j,r in enumerate(other) if mask>>j&1}
                    target=start
                    while target in singleton:
                        target+=1
                    self.assertLessEqual(target,extinct)
                    exhaustive+=1
        self.assertEqual(exhaustive,28160)

    def test_unique_future_certificate_must_bridge_intervening_chain(self):
        for first in range(1,10):
            for final in range(first+1,11):
                good=list(range(first,final+1))
                self.assertGreater(advance(first,good),final)
                for gap in range(first,final):
                    bad=[v for v in good if v!=gap]
                    self.assertLessEqual(advance(first,bad),final)
                    self.assertLessEqual(advance(first,bad),gap)
                    # A rank that was physically unique can be counted only
                    # once the whole increasing intervening corridor appears.
                    self.assertEqual(bad.count(final),1)

    def test_duplicate_intervening_card_also_prevents_passing_monopoly(self):
        for t in range(1,10):
            cert=t+1
            row=[t,t,cert]
            self.assertEqual(advance(t,row),t)
            self.assertEqual(row.count(cert),1)

    def test_current_rank_certificate_always_counts(self):
        for t in range(1,11):
            self.assertGreater(advance(t,[t,1 if t!=1 else 2]),t)


if __name__=="__main__":
    unittest.main()
