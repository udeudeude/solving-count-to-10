"""H164 skeptical cross-checks: physical semantics, exact mass and information tax."""
import unittest
from math import factorial
from random import Random

from game import deal, play
from h150_fanout_prefix_ceiling import opening_only
from h163_public_entropy_six import LIVE, entropy_profile
from h164_payoff_information_six import (
    ambiguity_totals, payoff_profile, published_plan, inspect_deal,
    paired_summary, NAMES,
)


class H164SkepticalTests(unittest.TestCase):
    def test_exact_synthetic_opposing_world_disagreement(self):
        tables = ({(1,2):1, (4,5):5},)
        example = {(0,(1,2)): (5,3), (0,(4,5)): (7,0)}
        z = ambiguity_totals(example, tables)
        self.assertEqual(z["pivotal"], 15)
        self.assertEqual(z["tax"], 3)
        self.assertEqual(z["regret"], 0)
        self.assertEqual(z["conflict_pivotal"], 8)
        self.assertEqual(z["conflicting_types"], 1)
        opposite = ({(1,2):2, (4,5):4},)
        q = ambiguity_totals(example, opposite)
        self.assertEqual(q["tax"], 3)
        self.assertEqual(q["regret"], 2+7)
        self.assertEqual(q["pivotal"], 15)
        with self.assertRaises(ValueError):
            ambiguity_totals({(0,(1,2)):(-1,1)}, tables)

    def test_exact_original_deal_replay_and_plan_mass(self):
        n = 0
        for seed in range(957600000,957600020):
            physical = deal(6,Random(seed))
            self.assertEqual([len(hand) for hand in physical],[5]*6)
            for name in NAMES:
                policy = LIVE[name]()
                target, history, residual = opening_only(physical,6,policy)
                won,trace = play(physical,policy,trace=True,cards_per_turn=1)
                self.assertEqual(trace[:len(history)],history)
                self.assertEqual(tuple(sorted(x for hand in physical for x in hand)),
                                 tuple(x for x in range(1,11) for _ in range(3)))
                if target>10:
                    continue
                p = payoff_profile(history,name)
                self.assertIn(p["status"],("dead","over_cap","measured"))
                if p["status"] != "measured":
                    continue
                tables,mass,stats = published_plan(history,name)
                self.assertEqual(mass,p["mass"])
                self.assertEqual(mass,entropy_profile(history,name)["mass"])
                self.assertEqual(p["expected_win_pp"],100*stats[2]/mass)
                self.assertLessEqual(p["tax_pp"],p["pivotal_pp"]/2+1e-10)
                self.assertGreaterEqual(p["regret_pp"],0)
                for seat,hand in enumerate(residual):
                    pair=tuple(sorted(hand))
                    self.assertIn(pair,tables[seat])
                    self.assertIn(tables[seat][pair],pair)
                n += 1
        self.assertGreater(n,0)

    def test_deal_independent_vs_public_dependence(self):
        for seed in range(957600100,957600108):
            z=inspect_deal(seed,audit=True)
            self.assertEqual(set(z),set(NAMES))
            for name in NAMES:
                self.assertIn(z[name]["status"],
                              ("won","dead","over_cap","measured"))
                if z[name]["status"]=="measured":
                    self.assertLessEqual(z[name]["mass"],
                        factorial(30)//factorial(5)**6)
                    self.assertGreaterEqual(z[name]["expected_win_pp"],0)
                    self.assertLessEqual(z[name]["expected_win_pp"],100)
            if all(z[name]["status"]=="measured" for name in NAMES):
                for name in NAMES:
                    self.assertGreaterEqual(z[name]["private_bits"],0)

    def test_aggregation_and_invalid_public(self):
        self.assertEqual(paired_summary([]),{"n":0})
        self.assertEqual(paired_summary([0,1,-1])["mean"],0)
        with self.assertRaises(ValueError):
            payoff_profile((),"H126")
        with self.assertRaises(ValueError):
            payoff_profile(((1,(),1),)*3,"H155")
        with self.assertRaises(ValueError):
            payoff_profile((),"nonexistent")

if __name__=="__main__":
    unittest.main()
