"""Original-engine and actual-policy likelihood checks of beacon continuations."""
import unittest
from random import Random

from game import deal,play
from final_round_reservation import independent_replay
from beacon_conditioned_standard import arms,cohort


class BeaconConditionedTests(unittest.TestCase):
    def test_prearranged_policies_are_local_and_legal(self):
        for n,seat,seed in ((5,1,483510049),(6,0,483600624)):
            team=arms(n,seat,1,7)
            physical=deal(n,Random(seed))
            result={}
            for name,policy in team.items():
                won,history=play(physical,policy,Random(seed+10_000_000),
                                 cards_per_turn=1,trace=True)
                self.assertEqual(independent_replay(physical,history)>10,won)
                result[name]=history
            self.assertEqual(result["beacon_reference"][:30//n-2],
                             result["beacon_conditioned"][:30//n-2])

    def test_policy_conditioned_actual_physical_world(self):
        cohort(5,483_910_000,3,seat=1,audit=3)
        cohort(6,483_920_000,2,seat=0,audit=2)


if __name__=="__main__":
    unittest.main()
