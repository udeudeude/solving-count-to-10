import unittest
from h377_mode_union_audit import audit
class H377OriginalArchive(unittest.TestCase):
    def test_exact_crosscount_hindsight_selector(self):
        expected={4:(449,443,418,434,478,29,7),
                  5:(316,379,186,284,346,30,44),
                  6:(143,228,76,116,174,31,24)}
        for n,x in audit().items():
            self.assertEqual(tuple(x[k] for k in (
                "champion","physical","best_fixed","any_mode",
                "champion_or_any","champion_rescues",
                "exactly_one_winning_mode")),expected[n])
            self.assertLessEqual(x["any_mode"],x["physical"])
            self.assertEqual(sum(b["any_mode"] for b in x["blocks"]),x["any_mode"])
            self.assertEqual(sum(b["champion_or_any"] for b in x["blocks"]),
                             x["champion_or_any"])
if __name__=="__main__":
    unittest.main()
