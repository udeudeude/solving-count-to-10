"""H386 scientific provenance and identical-sample checks."""
import unittest
from h386_early_slot_rescue_attribution import STARTS,cohort

class H386Tests(unittest.TestCase):
    def test_only_original_h384_development_blocks(self):
        self.assertEqual(STARTS,(20402400000,20402410000))
        with self.assertRaises(ValueError):
            cohort(20402500000,2)

if __name__=="__main__":
    unittest.main()
