"""Skeptical independent finite-state checks for H336 legal game ceilings."""
import unittest

from h134_prefix_ceiling_standard import omniscient_two_rounds
from h336_independent_terminal_feasibility import (
    independent_exact_oracle, independent_advance, audit, STARTS, N,
)

class H336SkepticalTests(unittest.TestCase):
    def test_four_one_round_never_counts_two_unused_cards(self):
        fail=((9,10),(2,2),(3,),(4,))
        win=((9,2),(10,5),(3,),(4,))
        self.assertFalse(independent_exact_oracle(9,fail))
        self.assertTrue(independent_exact_oracle(9,win))
        self.assertEqual(independent_exact_oracle(9,fail),
                         omniscient_two_rounds(9,fail))
        self.assertEqual(independent_advance(10,(10,2)),11)

    def test_all_count_primaries_do_not_infer_live_hidden_hands(self):
        # The exhaustive offline oracle receives privately held residuals
        # ONLY from a postgame audit, never from the policy.
        for players in (4,5,6):
            for start in STARTS[players][:1]:
                out=audit(players,start,2)
                self.assertEqual(out["games"],2)
                self.assertTrue(out["offline_oracle_not_playable"])
                self.assertEqual(out["remaining_full_rounds"],
                                 1 if players==4 else 2)
                self.assertEqual(out["stats"]["games"],2)
                with self.assertRaises(ValueError):
                    audit(players,start+1,2)
                with self.assertRaises(ValueError):
                    audit(players,start,N+1)

    def test_offline_5_and_6_simple_exact_two_rounds(self):
        for n in (5,6):
            for before in (1,6,9,10):
                residual=tuple((i%10+1,(i+2)%10+1) for i in range(n))
                self.assertEqual(independent_exact_oracle(before,residual),
                                 omniscient_two_rounds(before,residual))
                self.assertTrue(independent_exact_oracle(11,residual))

if __name__=="__main__":unittest.main()
