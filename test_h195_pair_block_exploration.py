"""Skeptical H195 exact objective, monotone pair changes and restricted scope."""
import unittest
from h193_pair_signal import exact
from h195_pair_block_exploration import ascend,pair_best

class H195Tests(unittest.TestCase):
    def test_h186_remains_fixed_point(self):
        for n in (4,5,6):
            expected=exact(n,{})
            after,mask=ascend(n,(0,)*n,1)
            self.assertEqual(after,expected)

    def test_pairwise_improvement_and_global_score_consistency(self):
        for n in (4,5,6):
            prior=tuple((37*(seat+1))%256 for seat in range(n))
            old=exact(n,dict(enumerate(prior)))
            value,mask=ascend(n,prior,2)
            self.assertGreaterEqual(value,old)
            self.assertEqual(value,exact(n,dict(enumerate(mask))))
            gain,(a,b)=pair_best(n,0,1,mask)
            self.assertEqual(exact(n,{k:(v ^ (a if k==0 else b if k==1 else 0))
                                      for k,v in enumerate(mask)})-value,gain)

if __name__=="__main__":unittest.main()
