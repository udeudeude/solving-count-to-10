import unittest
from h419_four_sixth_window import STARTS, sixth_window, last_round_possible, examine

class TestH419(unittest.TestCase):
    def test_double_ten_owner_can_be_repaired_at_sixth_row(self):
        hands=[[10,1,2],[10,3,4],[5,6],[7,8]]
        old=(10,10,5,7)
        d=sixth_window(10,hands,old)
        self.assertEqual(d["first_options"],36)
        self.assertGreater(d["winning_first_actions"],0)
        self.assertEqual(d["min_sixth_row_switches"],1)
        self.assertTrue(last_round_possible(10,[[10,1],[10,3],[5],[7]]) is False)

    def test_rank_extinct_is_impossible(self):
        d=sixth_window(10,[[1,2,3],[4,5,6],[7,8],[8,9]],(1,4,7,8))
        self.assertIsNone(d["min_sixth_row_switches"])
        self.assertEqual(d["winning_first_actions"],0)

    def test_invalid_physical_geometry(self):
        with self.assertRaises(ValueError):
            sixth_window(1,[[1]*3]*4,(1,1,1,1))
        with self.assertRaises(ValueError):
            last_round_possible(1,[[1,2]]*4)

    def test_new_original_source_seeds(self):
        for seed in STARTS:
            row=examine(seed)
            self.assertIn(row["champion_won"],(True,False))
            if not row["early_won_before_six"]:
                self.assertFalse(row["feasible_after_six"] and not row["feasible_after_five"])
                self.assertEqual(row["feasible_after_five"],
                                 row["min_sixth_row_switches"] is not None)

if __name__=="__main__": unittest.main()
