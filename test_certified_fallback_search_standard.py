"""Skeptical H93 audits: legal choices, frozen H92 equivalence, source replay."""
import unittest
from random import Random
from game import deal,play
from certified_fallback_search_standard import (
    CertifiedRecovery,choose_recovery,cohort)
from private_monopoly_certificate_standard import PrivateMonopolyShield
from standard_champions import baseline_standard
from final_round_reservation import independent_replay


class Frozen:
    def __call__(self, hand,target,history,seat,rng):
        return 4 if 4 in hand else min(hand)


class RecoveryTests(unittest.TestCase):
    def test_all_six_modes_private_only_and_legal(self):
        history=((1,((0,3),(1,3),(2,4),(3,4)),1),)
        for mode in ("h92","conserve","scarcity","release",
                     "rotation","blocker_first"):
            policy=CertifiedRecovery(4,Frozen(),mode)
            hand=(3,4,5,7)
            card=policy(hand,1,history,2,Random(1))
            self.assertIn(card,hand)
            self.assertNotEqual(card,4)
        self.assertEqual(CertifiedRecovery(4,Frozen(),"h92")(
            (3,4,5,7),1,history,2,Random(1)),3)
        for mode in ("bogus",):
            with self.assertRaises(ValueError):
                CertifiedRecovery(5,Frozen(),mode)
    def test_frozen_h92_policy_identical_on_physical_deals(self):
        for players in (4,5,6):
            base=baseline_standard(players)
            original=PrivateMonopolyShield(players,base)
            clone=CertifiedRecovery(players,base,"h92")
            for offset in range(12):
                seed=530000000+10000*players+offset
                physical=deal(players,Random(seed))
                a,ha=play(physical,original,Random(seed+10_000_000),trace=True)
                b,hb=play(physical,clone,Random(seed+10_000_000),trace=True)
                self.assertEqual((a,ha),(b,hb),(players,seed))
                self.assertEqual(independent_replay(physical,hb)>10,b)
    def test_baseline_no_regret_on_small_new_cohorts(self):
        for players in (4,5,6):
            outcomes=cohort(players,530100000+players*10000,18,audit=18)
            for name in outcomes:
                if name=="baseline": continue
                self.assertFalse(any(a and not b for a,b in
                    zip(outcomes["baseline"],outcomes[name])))
    def test_cannot_rewrite_uncertified_move(self):
        policy=CertifiedRecovery(4,Frozen(),"release")
        self.assertEqual(policy((4,5,6),1,(),0,Random(1)),4)


if __name__=="__main__":unittest.main()
