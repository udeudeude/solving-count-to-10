"""H615 independent finite-state proper-score and physical-pair checks."""
import unittest
import math
from itertools import combinations
from h611_weighted_holder_atlas import STARTS
from h614_pooled_obsolete_original import BLOCKS
from h615_holder_information_proper_score import models, score, paired_gain

class H615Tests(unittest.TestCase):
    def test_normalized_all_models_all_counts(self):
        train=[(0,0,1,7,1),(0,0,2,8,2),(1,1,2,6,3)]
        for n in (4,5,6):
            outputs=models(n,train)
            for kind, bysource in outputs.items():
                self.assertEqual(set(bysource),set(range(n)))
                for s in range(n):
                    p=bysource[s]
                    self.assertEqual(len(p),n*(n-1)//2)
                    self.assertTrue(all(x>0 for x in p.values()))
                    self.assertAlmostEqual(sum(p.values()),1.,places=12)
            self.assertEqual(
                outputs["global"][0],outputs["global"][n-1])

    def test_proper_score_calibration_controls(self):
        test=[(0,0,1,7,101)] * 20
        uniform=models(4,[])["uniform"]
        base=score(4,test,uniform)
        self.assertAlmostEqual(base["mean_logloss_nats"],math.log(6))
        self.assertAlmostEqual(base["mean_brier"],5/6)
        better=models(4,[(0,0,1,7,i) for i in range(15)])
        self.assertLess(score(4,test,better["global"])["mean_logloss_nats"],
                        base["mean_logloss_nats"])
        gain=paired_gain(test,uniform,better["global"])
        self.assertGreater(gain["mean_gain_nats"],0)
        self.assertAlmostEqual(gain["mean_gain_nats"],
                               math.log(better["global"][0][(0,1)]/(1/6)))
        self.assertAlmostEqual(gain["se"],0)

    def test_source_ownership_no_curious_seat_or_hidden_world(self):
        train=[(0,0,1,1,1),(0,0,1,1,2),(1,2,3,1,3)]
        out=models(4,train)
        self.assertGreater(out["source_flat"][0][(0,1)],
                           out["source_flat"][1][(0,1)])
        self.assertGreater(out["source_flat"][1][(2,3)],
                           out["source_flat"][0][(2,3)])
        with self.assertRaises(ValueError):
            models(3,train)
        with self.assertRaises(ValueError):
            models(4,train,alpha=0)
        self.assertEqual(score(4,[],out["global"])["events"],0)

    def test_no_development_seed_reuse(self):
        for n in (4,5,6):
            tr=set(range(STARTS[n][0],STARTS[n][0]+200))
            aa=[set(range(s,s+200)) for s in BLOCKS[n]]
            self.assertFalse(tr & aa[0])
            self.assertFalse(tr & aa[1])
            self.assertFalse(aa[0] & aa[1])

if __name__=="__main__":
    unittest.main()
