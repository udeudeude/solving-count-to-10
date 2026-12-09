"""Skeptical tests: H323 own-hand legality, full prior and original game."""
import unittest
from collections import Counter
from random import Random
from game import deal, play
from h317_six_rank_firewall import H317Opening
from h323_middle_round_codesign import H323Opening,H323CoherentSix,h323_plan,cohort,MODES,STARTS
from exact_belief import prior_play_compatible
from final_round_reservation import independent_replay

class Tests(unittest.TestCase):
    def test_original_rules_first_charter_and_physical_actions(self):
        for mode in MODES:
            policy=H323Opening(mode)
            for seed in range(3520060000,3520060025):
                hands=deal(6,Random(seed))
                self.assertEqual(tuple(map(len,hands)),(5,)*6)
                self.assertEqual(Counter(v for h in hands for v in h),
                                 Counter({v:3 for v in range(1,11)}))
                won,h=play(hands,policy,Random(seed+10000000),
                           trace=True,cards_per_turn=1)
                self.assertEqual(won,independent_replay(hands,h)>10)
                old=play(hands,H317Opening("duplicate_cyclic"),
                         Random(seed+10000000),
                         trace=True,cards_per_turn=1)[1]
                self.assertEqual(h[0],old[0])
                counts=Counter(v for _seat,v in h[0][1])
                self.assertFalse(any(counts[r]==3 for r in range(1,7)))
        with self.assertRaises(ValueError):H323Opening("unknown")
        with self.assertRaises(ValueError):H323CoherentSix("unknown")

    def test_public_mutex_and_own_hand_only(self):
        public=((1,tuple((i,2 if i==0 else 10) for i in range(6)),1),)
        policy=H323Opening("mutex")
        for seat in range(6):
            card=policy((2,3,4,5),2,public,seat,Random(0))
            self.assertIn(card,(2,3,4,5))

    def test_exact_original_deal_posterior_support(self):
        eligible=0
        for mode in MODES:
            for seed in range(3520060025,3520060043):
                hands=deal(6,Random(seed))
                won,h=play(hands,H323CoherentSix(mode),
                           Random(seed+10000000),trace=True,cards_per_turn=1)
                self.assertEqual(won,independent_replay(hands,h)>10)
                if len(h)<4:continue
                table,mass,stats=h323_plan(tuple(h[:3]),mode)
                if not table:continue
                eligible+=1
                self.assertTrue(0<=stats[1]<=stats[2]<=mass)
                rest=[list(hand) for hand in hands]
                for _before,moves,_after in h[:3]:
                    for seat,card in moves:rest[seat].remove(card)
                for seat,hand in enumerate(rest):
                    own=tuple(sorted(hand))
                    self.assertTrue(prior_play_compatible(
                        H323Opening(mode),own,h[:3],seat))
                    self.assertIn(own,table[seat])
                    self.assertIn(table[seat][own],own)
        self.assertGreater(eligible,0)

    def test_small_fixed_paired_cohorts(self):
        for mode in MODES:
            result=cohort(mode,STARTS[0],4,audit=4)
            self.assertTrue(result["independent_original_physical_replay"])
            self.assertFalse(result["untouched_holdouts_used"])
            with self.assertRaises(ValueError):
                cohort(mode,STARTS[0]+1,4)

if __name__=="__main__":unittest.main()
