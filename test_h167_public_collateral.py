"""H167 skeptical engine, physical and rank-reserve invariants."""
import unittest
from collections import Counter
from random import Random
from game import deal,play
from h134_prefix_ceiling_standard import CUT, omniscient_two_rounds
from h150_fanout_prefix_ceiling import opening_only,fatal_public_rank
from h167_public_collateral import PublicCollateral,collateral_choice,MODES


class H167Tests(unittest.TestCase):
    def test_collateral_rule_and_auditable_certificate(self):
        h=(1,3,3,6,6)
        shown=Counter()
        self.assertEqual(collateral_choice(h,1,shown,6,"fresh_near"),3)
        self.assertEqual(collateral_choice(h,1,shown,6,"least_spent"),3)
        self.assertEqual(collateral_choice(h,1,shown,6,"beyond_span"),None)
        self.assertEqual(collateral_choice(h,1,shown,5,"beyond_span"),6)
        shown.update([6])
        self.assertEqual(collateral_choice(h,1,shown,6,"monopoly_beacon"),6)
        self.assertEqual(collateral_choice(h,1,shown,6,"fresh_near"),3)
        shown.update([3])
        self.assertIsNone(collateral_choice(h,1,shown,6,"fresh_near"))
        for mode in MODES:
            choice=collateral_choice(h,1,shown,6,mode)
            if choice is not None:
                self.assertGreater(choice,1)
                self.assertGreaterEqual(h.count(choice),2)
        with self.assertRaises(ValueError):
            collateral_choice(h,1,shown,6,"unknown")

    def test_all_counts_legal_full_games_and_exact_ceilings(self):
        for players in (4,5,6):
            expected=(8,8,7,7) if players==4 else (30//players,)*players
            for seed in range(20):
                physical=deal(players,Random(967000000+players*1000+seed))
                self.assertEqual(tuple(map(len,physical)),expected)
                for mode in MODES:
                    policy=PublicCollateral(players,mode)
                    target,hist,residual=opening_only(physical,players,policy)
                    # A rare early victory stops the opening immediately;
                    # only live cutoffs need <=2 residual cards per seat.
                    if target <= 10:
                        self.assertEqual(len(hist),CUT[players])
                        self.assertLessEqual(max(map(len,residual),default=0),2)
                    feasible=omniscient_two_rounds(target,residual)
                    self.assertFalse(fatal_public_rank(target,hist) and feasible)
                    outcome,trace=play(physical,policy,trace=True,
                                       cards_per_turn=1)
                    self.assertEqual(hist,trace[:len(hist)])
                    self.assertFalse(outcome and not feasible)
                    for round_index,(_t,moves,_after) in enumerate(trace):
                        self.assertEqual(
                            tuple(seat for seat,_ in moves),
                            tuple(seat for seat,h in enumerate(physical)
                                  if len(h)>round_index))

    def test_only_own_hand_and_attributable_history(self):
        for p in (4,5,6):
            for mode in MODES:
                policy=PublicCollateral(p,mode)
                hand=(1,3,3,7,7)
                history=()
                choice=policy(hand,1,history,p-1,Random(0))
                self.assertIn(choice,hand)
                self.assertIsInstance(choice,int)


if __name__ == "__main__":
    unittest.main()
