"""H385 verifies preregistered seed gate and unchanged H384 candidate."""
import unittest
from h385_four_slot_replication import STARTS,GAMES,compare,cohort
from h384_early_slot_coherent_four import H384CoherentFour

class H385Tests(unittest.TestCase):
    def test_registered_nonholdout_seeds(self):
        self.assertEqual(STARTS,(20402500000,20402520000))
        self.assertEqual(GAMES,1500)
        with self.assertRaises(ValueError):
            cohort(20402400000,2,2)
    def test_original_policy_reused(self):
        self.assertEqual(H384CoherentFour("bayes").terminal,"bayes")
        self.assertEqual(compare([0,1,0,0],[1,0,0,0])["rescues"],1)

if __name__=="__main__":
    unittest.main()
