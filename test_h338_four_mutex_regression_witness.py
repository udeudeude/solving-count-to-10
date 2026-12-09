"""Independent skeptical original 30-card H262 rescue and regression tests."""
import unittest
from h338_four_mutex_regression_witness import audit,WITNESSES

class H338Tests(unittest.TestCase):
    def test_real_legal_regression_and_rescue(self):
        r=audit(WITNESSES["first_corrected_regression"])
        self.assertTrue(r["arms"]["H220"]["won"])
        self.assertFalse(r["arms"]["H262"]["won"])
        self.assertTrue(r["common_first_five_rounds"])
        self.assertLessEqual(len(r["arms"]["H262"]["rounds"]),7)
        x=audit(WITNESSES["first_corrected_rescue"])
        self.assertFalse(x["arms"]["H220"]["won"])
        self.assertTrue(x["arms"]["H262"]["won"])
        self.assertLessEqual(len(x["arms"]["H220"]["rounds"]),7)

    def test_unregistered_rejected(self):
        with self.assertRaises(ValueError):audit(7331002304)

if __name__=="__main__":unittest.main()
