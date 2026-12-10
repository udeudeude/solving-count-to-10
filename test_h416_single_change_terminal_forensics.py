import unittest
from h416_single_change_terminal_forensics import SEED, examine


class H416Tests(unittest.TestCase):
    def test_original_source_changed_deal_and_certificate(self):
        data=examine(SEED)
        self.assertEqual(data["original_seed"],20405600074)
        self.assertGreaterEqual(len(data["changed_seats"]),1)
        self.assertLessEqual(data["genuine_joint_actions"],32)
        self.assertLessEqual(data["omniscient_winning_joint_actions"],
                             data["genuine_joint_actions"])
        self.assertTrue(all(not win for win in data["winners"].values()))
        # Every switched seat was certified outside any winning OLD world.
        for value in data["changed_pair_membership"]:
            self.assertFalse(value["is_H216_winning_supported"])
        self.assertEqual([len(h) for h in
                          data["FOR_FORENSIC_ONLY_true_terminal_hands"]],[2]*5)


if __name__=="__main__":
    unittest.main()
