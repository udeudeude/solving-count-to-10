"""H178 frozen holdout safeguards and independent exact-p sanity checks."""
import unittest
from h178_independent_six import BLOCKS, COUNT, exact_p, block

class H178Tests(unittest.TestCase):
    def test_fixed_untouched_ranges(self):
        self.assertEqual(BLOCKS,(983600000,984600000))
        self.assertEqual(COUNT,4000)
        self.assertTrue(BLOCKS[0]+COUNT < BLOCKS[1])
        with self.assertRaises(ValueError):
            block(981600000)

    def test_paired_test_cases(self):
        self.assertEqual(exact_p(0,0),1.)
        self.assertEqual(exact_p(1,0),1.)
        self.assertEqual(exact_p(4,0),0.125)
        self.assertEqual(exact_p(0,10),2/(2**10))
        self.assertEqual(exact_p(5,5),1.)

if __name__=="__main__":
    unittest.main()
