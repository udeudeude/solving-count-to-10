"""Exact abstract final-row checks of H498, independent of game.py/H495."""
import itertools
import unittest
from collections import Counter


def count_once(target, values):
    occur = Counter(values)
    while occur[target] == 1:
        target += 1
    return target


class H498Checks(unittest.TestCase):
    def test_all_certified_four_vetoes_cannot_rescue(self):
        examined=0
        strict_losses=0
        for target in range(2,6):
            for future in range(target+1,7):
                for obsolete in range(1,target):
                    allowed = [x for x in range(1,7) if x != future]
                    for others in itertools.product(allowed, repeat=3):
                        base=count_once(target,(future,)+others)
                        veto=count_once(target,(obsolete,)+others)
                        self.assertLessEqual(veto,base,(
                            target,future,obsolete,others))
                        strict_losses+=int(veto<base)
                        examined+=1
        self.assertGreater(examined,1000)
        self.assertGreater(strict_losses,0)
        print("H498_FOUR_CERTIFIED_EXHAUSTIVE",examined,strict_losses,
              flush=True)

    def test_why_the_same_claim_fails_for_uncertified_rank(self):
        # One copy was spent earlier; the current row can still contain two.
        # Removing one such proposed card can turn the other into a singleton.
        self.assertEqual(count_once(2,(3,3,2,4)),3)
        self.assertEqual(count_once(2,(1,3,2,4)),5)


if __name__=="__main__":
    unittest.main()
