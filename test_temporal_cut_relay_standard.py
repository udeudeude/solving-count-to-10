"""Source-engine/legal-information audit for temporal-cut FIVE/SIX pilot."""
import unittest
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from policy_conditioned_posterior import actual_shield
from terminal_ceiling_standard import opening_length
from temporal_cut_relay_standard import TemporalCutRelay


class TemporalCutTests(unittest.TestCase):
    def test_requires_five_six_and_offset(self):
        for players,offset in ((4,2),(5,0),(6,7)):
            with self.assertRaises(ValueError):
                TemporalCutRelay(players,object(),offset)

    def test_public_cut_does_not_change_opening_or_violate_engine(self):
        for players in (5,6):
            base=actual_shield(players)
            for seed in range(470000000+players*100,470000007+players*100):
                hands=deal(players,Random(seed))
                bw,bh=play(hands,base,Random(seed+10_000_000),
                            trace=True,cards_per_turn=1)
                for offset in (1,2,3,4):
                    policy=TemporalCutRelay(players,base,offset)
                    won,h=play(hands,policy,Random(seed+10_000_000),
                               trace=True,cards_per_turn=1)
                    self.assertEqual(bh[:opening_length(players)],
                                     h[:opening_length(players)])
                    self.assertEqual(won,independent_replay(hands,h)>10)
                    self.assertTrue(all(len(moves)==players for _,moves,_ in h))

    def test_public_cut_is_private_local_rule(self):
        seen=[]
        def dummy(hand,target,history,player,rng):
            seen.append((tuple(hand),target,history,player))
            return hand[-1]
        for players in (5,6):
            # No access to an initial deal or opponent hands exists in
            # this explicit call interface.
            policy=TemporalCutRelay(players,dummy,2)
            self.assertEqual(policy((3,9),3,(),0,Random(0)),9)
            self.assertEqual(seen[-1][0],(3,9))


if __name__=="__main__":
    unittest.main()
