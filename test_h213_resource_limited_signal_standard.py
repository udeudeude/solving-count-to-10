"""Independent H213 tests: legality, information boundary and resource promise."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from h186_count_certificate_standard import CHARTERS, SIZES
from h202_zero_claim_rescue_standard import H202ZeroClaimCharter
from h213_resource_limited_signal_standard import (
    H213SoftParity, MODES, SEEDS, soft_collateral, cohort)
from final_round_reservation import independent_replay


class H213Skeptic(unittest.TestCase):
    def test_deliberate_erasure_and_duplicate_budget(self):
        # Holder tries odd parity, no local duplicate of odd card.
        self.assertEqual(soft_collateral((1,2,2,5,8),8,"duplicate"),8)
        self.assertEqual(soft_collateral((1,2,2,5,8),8,"duplicate_high"),8)
        # Holder can signal through a duplicate 3, but it is below baseline 8.
        self.assertEqual(soft_collateral((1,3,3,8,9),8,"duplicate"),3)
        self.assertEqual(soft_collateral((1,3,3,8,9),8,"duplicate_high"),8)
        # Nonholder wants even parity and can burn two copies of 2.
        self.assertEqual(soft_collateral((2,2,3,9),9,"duplicate"),2)
        self.assertEqual(soft_collateral((2,2,3,9),9,"duplicate_high"),9)
        self.assertRaises(ValueError,soft_collateral,(1,2,3),1,"duplicate")

    def test_frozen_restrictions(self):
        self.assertRaises(ValueError,H213SoftParity,3,"duplicate")
        self.assertRaises(ValueError,H213SoftParity,6,"invalid")
        self.assertRaises(ValueError,cohort,4,999999,2,1)

    def test_preserves_original_one_card_claimants_and_budget_invariants(self):
        for players in (4,5,6):
            fixed=H202ZeroClaimCharter(players)
            modes=[H213SoftParity(players,b) for b in MODES]
            changes=0
            for k in range(70):
                hands=deal(players,Random(1491300000+1000*players+k))
                self.assertEqual(tuple(map(len,hands)),SIZES[players])
                first=[fixed(tuple(h),1,(),seat,Random(0))
                       for seat,h in enumerate(hands)]
                for rule in modes:
                    new=[rule(tuple(h),1,(),seat,Random(0))
                         for seat,h in enumerate(hands)]
                    self.assertEqual([seat for seat,v in enumerate(new) if v==1],
                                     [seat for seat,v in enumerate(first) if v==1])
                    for seat,(h,old,now) in enumerate(zip(hands,first,new)):
                        self.assertIn(now,h)
                        if now!=old:
                            changes+=1
                            self.assertNotIn(seat,CHARTERS[players])
                            self.assertLess(h.count(1),2)
                            self.assertNotEqual(now,1)
                            self.assertGreaterEqual(Counter(h)[now],2)
                            self.assertEqual(now%2,int(1 in h))
                            if rule.budget=="duplicate_high":
                                self.assertGreaterEqual(now,old)
                for rule in modes:
                    won,history=play(hands,rule,Random(k),trace=True,cards_per_turn=1)
                    self.assertEqual(independent_replay(hands,history)>10,won)
                    for rnd,(_before,moves,_after) in enumerate(history):
                        self.assertEqual(tuple(s for s,_ in moves),tuple(
                            s for s,h in enumerate(hands) if len(h)>rnd))
            self.assertGreater(changes,0)

    def test_small_new_seed_paired_original_deals(self):
        for players in (4,5,6):
            feasible,actual=cohort(players,SEEDS[players][0],3,audit=3)
            for key in ("fixed","active_odd","soft_duplicate","soft_duplicate_high"):
                self.assertEqual(len(feasible[key]),3)
                self.assertEqual(len(actual[key]),3)
                for a,b in zip(actual[key],feasible[key]):
                    self.assertLessEqual(a,b)


if __name__=="__main__":
    unittest.main()
