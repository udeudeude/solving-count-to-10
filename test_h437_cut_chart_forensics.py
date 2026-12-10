"""H437 exact witness source provenance and retrospective policy separation."""
import unittest
from h437_cut_chart_forensics import inspect, WITNESSES

class H437WitnessTests(unittest.TestCase):
    def test_actual_original_paired_regression_and_rescue_examples(self):
        cases={
          (5,20406450004):("pair",True,False),
          (5,20406450009):("pair",False,True),
          (5,20406450001):("reserve",False,True),
          (6,20406460033):("pair",True,False),
          (6,20406460023):("pair",False,True),
          (6,20406461007):("pair",False,True),
          (6,20406461125):("pair",True,False),
        }
        for (n,seed),(arm,want_new,want_old) in cases.items():
            x=inspect(n,seed)
            self.assertEqual(x["full_original_winners"][arm],want_new)
            self.assertEqual(x["full_original_winners"]["champion"],want_old)
            self.assertTrue(x["changed_penultimate_cards"][arm])
            self.assertGreaterEqual(x["target"],1)

    def test_only_fixed_original_witnesses_and_hidden_separation(self):
        for n,seeds in WITNESSES.items():
            for seed in seeds:
                x=inspect(n,seed)
                self.assertTrue(0<=x["publicly_preagreed_cut"]<=10)
                self.assertEqual(len(x["residual_actual_hidden_pairs"]),n)
                self.assertTrue(all(len(h)==2 for h in x["residual_actual_hidden_pairs"]))
                self.assertEqual(set(x["full_original_winners"]),
                                 {"champion","pair","reserve"})
        with self.assertRaises(ValueError):
            inspect(3,123)

if __name__=="__main__":unittest.main()
