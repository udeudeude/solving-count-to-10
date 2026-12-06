"""H151 independently checks source game and one-round-only promises."""
import unittest
from random import Random
from game import deal,play
from h151_one_round_fanout import arms,names,ROUNDS,MODES,OneRoundTargetFanout
from h150_fanout_prefix_ceiling import opening_only
from h134_prefix_ceiling_standard import CUT,omniscient_two_rounds
from final_round_reservation import independent_replay


class OneRoundFanoutSkeptic(unittest.TestCase):
    def test_only_one_registered_round_can_change(self):
        for players in (4,5,6):
            self.assertEqual(len(names(players)),len(ROUNDS[players])*len(MODES))
            for mode in MODES:
                for round_idx in ROUNDS[players]:
                    strategy=OneRoundTargetFanout(players,round_idx,mode)
                    for seed in range(14):
                        physical=deal(players,Random(923000000+10000*players+seed))
                        target,history,residual=opening_only(physical,players,strategy)
                        baseline=arms(players)["baseline"]
                        _old,old_history,_r=opening_only(physical,players,baseline)
                        # Prior rounds cannot differ, and the policy is eligible
                        # for divergence only when chosen round is reached.
                        self.assertEqual(history[:round_idx],
                                         old_history[:round_idx])
                        self.assertEqual(len(history)<=CUT[players],True)
                        feasible=omniscient_two_rounds(target,residual)
                        won,source=play(
                            physical,strategy,Random(0),trace=True,cards_per_turn=1)
                        self.assertEqual(source[:len(history)],history)
                        self.assertEqual(independent_replay(physical,source)>10,
                                         won)
                        self.assertTrue(not won or feasible)
                        self.assertEqual(tuple(map(len,physical)),
                            (8,8,7,7) if players==4 else (30//players,)*players)

    def test_only_public_and_private_input(self):
        for players in (4,5,6):
            hand=deal(players,Random(925000000))[0]
            for mode in MODES:
                for r in ROUNDS[players]:
                    policy=OneRoundTargetFanout(players,r,mode)
                    first=policy(tuple(hand),1,(),0,Random(0))
                    second=policy(tuple(hand),1,(),0,Random(9000))
                    self.assertEqual(first,second)
                    self.assertIn(first,hand)

    def test_configuration_guards(self):
        for n,r,m in ((3,0,"pair_relay"),(6,3,"triple_relay"),
                       (4,0,"pair_relay"),(5,2,"oracle")):
            with self.assertRaises(ValueError):OneRoundTargetFanout(n,r,m)
        with self.assertRaises(ValueError):arms(3)


if __name__=="__main__":
    unittest.main()
