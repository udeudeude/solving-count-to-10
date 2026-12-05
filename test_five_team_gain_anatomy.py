"""Skeptical tests for FIVE rescue geometry and legal original game execution."""
import unittest
from five_team_gain_anatomy import changed_seats, cohort


class MechanismTests(unittest.TestCase):
    def test_count_changed_physical_seats(self):
        a=((0,1),(1,2),(2,3),(3,4),(4,5))
        b=((0,1),(1,9),(2,3),(3,8),(4,5))
        self.assertEqual(changed_seats(a,a),0)
        self.assertEqual(changed_seats(a,b),2)
        self.assertEqual(changed_seats(b,a),2)
        with self.assertRaises(ValueError):
            changed_seats(a,b[:-1])
    def test_real_five_source_engine_and_paired_accounting(self):
        result=cohort(516500000,12,audit=12)
        c=result["counts"]
        self.assertEqual(c["total"],12)
        self.assertEqual(c["new_wins"]-c["old_wins"],
                         c.get("outcome_rescue",0)-c.get("outcome_regression",0))
        self.assertEqual(c["reached_penultimate"],
                         sum(v for k,v in c.items()
                             if k.startswith("changed_")))
        for k in c:
            if k.startswith("outcome_rescue_changes_") or k.startswith("outcome_regression_changes_"):
                self.assertNotEqual(k.split("_")[-1],"0")


if __name__=="__main__":unittest.main()
