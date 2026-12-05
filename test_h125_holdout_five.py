"""H125 skeptical original-game source and independent runner checks."""
import unittest
from h125_holdout_five import cohort,exact_sign_p


class HoldoutFiveTests(unittest.TestCase):
    def test_sign_exact(self):
        self.assertEqual(exact_sign_p(0,0),1.)
        self.assertEqual(exact_sign_p(4,1),0.375)
        self.assertEqual(exact_sign_p(3,0),0.25)
    def test_nonholdout_source_smoke(self):
        out=cohort(997500500,2,2)
        self.assertEqual({k:len(v) for k,v in out.items()},
                         {"h75":2,"corrected":2})


if __name__=="__main__":
    unittest.main()
