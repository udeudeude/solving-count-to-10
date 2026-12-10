"""Independent skeptical edge-case and archived source tests for H374."""
import unittest
from h374_feasibility_conversion_audit import read_archive, dissect, audit


class IndependentH374Tests(unittest.TestCase):
    def test_four_way_loss_decomposition_and_seed(self):
        # 3 originals; one loses physically, one remains possible but fails,
        # and one becomes physically possible but is not actually converted.
        base_f = [1, 1, 0]
        base_w = [1, 1, 0]
        new_f = [0, 1, 1]
        new_w = [0, 0, 0]
        a = dissect(base_f, base_w, new_f, new_w, [10, 11, 12])["counts"]
        self.assertEqual(a["actual_regressions"], 2)
        self.assertEqual(a["actual_regression_now_physically_impossible"], 1)
        self.assertEqual(a["actual_regression_but_still_feasible"], 1)
        self.assertEqual(a["newly_feasible_but_not_converted"], 1)
        self.assertEqual(a.get("newly_feasible_and_converted", 0), 0)

    def test_reject_actual_win_without_physical_possibility(self):
        with self.assertRaises(AssertionError):
            dissect([1], [1], [0], [1], [23])

    def test_literal_archived_original_cohorts(self):
        self.assertEqual({n: len(x) for n, x in read_archive().items()},
                         {4: 2, 5: 2, 6: 2})
        r = audit()["results"]
        self.assertEqual(r["6"]["near_budget"]["counts"][
            "newly_feasible_but_not_converted"], 71)
        self.assertEqual(r["6"]["near_budget"]["counts"][
            "actual_regression_but_still_feasible"], 18)
        self.assertEqual(r["6"]["resource_reroute"]["counts"][
            "newly_feasible_and_converted"], 4)
        self.assertEqual(r["5"]["near_budget"]["counts"][
            "actual_regression_but_still_feasible"], 72)
        self.assertEqual(r["4"]["near_budget"]["counts"][
            "actual_regression_now_physically_impossible"], 164)
        for n in ("4", "5", "6"):
            for mode, result in r[n].items():
                counts = result["counts"]
                self.assertEqual(counts["newly_feasible_and_converted"] +
                                 counts["newly_feasible_but_not_converted"],
                                 counts["physical_rescues"])
                self.assertEqual(counts["actual_regression_but_still_feasible"] +
                                 counts["actual_regression_now_physically_impossible"],
                                 counts["actual_regressions"])


if __name__ == "__main__":
    unittest.main()
