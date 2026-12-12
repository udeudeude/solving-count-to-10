"""H546 skeptical game, own-hand/privacy and posterior-consistency checks."""
import unittest
from collections import Counter
from random import Random
from game import deal, play
from standard_champions import champion_standard
from h543_four_rank_mask_trial import role_pick
from h546_rank_safe_coherent_six import (
    STARTS, H546Opening, H546CoherentSix, h546_plan, trial, exact_p)
from exact_belief import prior_play_compatible
from final_round_reservation import independent_replay

class H546Tests(unittest.TestCase):
    def test_original_engine_for_all_priority_counts(self):
        for n in (4,5,6):
            for seed in range(5):
                hands=deal(n,Random(seed))
                self.assertEqual(Counter(v for h in hands for v in h),
                                 Counter({r:3 for r in range(1,11)}))
                self.assertEqual(tuple(map(len,hands)),
                                 (8,8,7,7) if n==4 else (30//n,)*n)
                won,hist=play(hands,lambda h,t,p,s,r: min(h),
                              Random(100+seed),trace=True)
                self.assertLessEqual(len(hist),{4:7,5:6,6:5}[n])
                self.assertEqual((independent_replay(hands,hist)>10),won)
                self.assertTrue(all(len(row)==n for _before,row,_after in hist))

    def test_new_first_action_identical_to_frozen_h543_risk(self):
        policy=H546Opening()
        for seed in range(70):
            hands=deal(6,Random(seed+20412100000))
            for seat,h in enumerate(hands):
                self.assertEqual(policy(tuple(h),1,(),seat,Random(1)),
                                 role_pick(tuple(h),seat,6,7))
                self.assertIn(policy(tuple(h),1,(),seat,Random(1)),h)
        with self.assertRaises(AssertionError):
            policy((1,2,3),1,(),0,Random(0))

    def test_private_policy_receives_no_foreign_cards(self):
        h=tuple(deal(6,Random(99))[3])
        p=H546Opening()
        observed={p(h,1,(),3,Random(k)) for k in range(10)}
        self.assertEqual(len(observed),1)
        self.assertEqual(observed.pop(),role_pick(h,3,6,7))

    def test_posterior_worlds_support_true_private_pairs(self):
        for seed in (20412150001,20412150002):
            initial=deal(6,Random(seed))
            won,history=play(initial,H546Opening(),Random(seed+10000000),
                             trace=True,cards_per_turn=1)
            if len(history)<4:continue
            first=tuple(history[:3])
            tables,mass,info=h546_plan(first)
            if not tables:continue
            self.assertGreater(mass,0)
            self.assertGreaterEqual(info[2],info[1])
            remaining=[list(h) for h in initial]
            for _before,row,_after in first:
                for seat,rank in row:remaining[seat].remove(rank)
            for seat,h in enumerate(remaining):
                pair=tuple(sorted(h))
                self.assertTrue(prior_play_compatible(H546Opening(),pair,first,seat))
                self.assertIn(pair,tables[seat])
                self.assertIn(tables[seat][pair],pair)

    def test_actual_complete_original_decks_and_zero_rewrite_baseline(self):
        for seed in (20412151001,20412151002):
            hands=deal(6,Random(seed))
            c, hc=play(hands,champion_standard(6),Random(seed+10000000),
                       trace=True,cards_per_turn=1)
            a,ha=play(hands,H546CoherentSix(),Random(seed+10000000),
                      trace=True,cards_per_turn=1)
            self.assertEqual(c,independent_replay(hands,hc)>10)
            self.assertEqual(a,independent_replay(hands,ha)>10)
            self.assertTrue(all(len(x[1])==6 for x in ha))
            self.assertLessEqual(len(ha),5)

    def test_paired_probability_boundaries(self):
        self.assertEqual(exact_p(0,0),1)
        self.assertEqual(exact_p(10,0),2/1024)
        self.assertEqual(exact_p(1,1),1)

    def test_frozen_seeds_guard(self):
        with self.assertRaises(ValueError):
            trial(20412160001,2,0)

if __name__=="__main__":
    unittest.main()
