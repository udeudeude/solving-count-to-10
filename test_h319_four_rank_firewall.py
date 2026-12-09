"""H319 independent FOUR one-card unequal-hand and exact changed-opening posterior skeptics."""
import unittest
from collections import Counter
from random import Random

from final_round_reservation import independent_replay
from game import deal,play
from h128_four_true_prior import compatible
from h316_protected_rank_charters import charter_action, CHARTS
from h319_four_rank_firewall import (
    GAMES,SEEDS,MODES,H319Opening,H319CoherentFour,h319_plan,cohort
)


class H319FourSkepticalTests(unittest.TestCase):
    def test_frozen_experiment_and_every_rank_firewall(self):
        self.assertEqual((GAMES,SEEDS,MODES),
            (300,(3201190400,3202190400),("duplicate_cyclic","low")))
        self.assertEqual(len(CHARTS[4]),10)
        with self.assertRaises(ValueError):H319Opening("invalid")
        with self.assertRaises(ValueError):H319CoherentFour("invalid")
        for seed in range(3200190000,3200190150):
            hands=deal(4,Random(seed))
            self.assertEqual(tuple(map(len,hands)),(8,8,7,7))
            self.assertEqual(Counter(v for h in hands for v in h),
                             Counter({v:3 for v in range(1,11)}))
            for mode in MODES:
                first=[]
                for seat,hand in enumerate(hands):
                    got=H319Opening(mode)(tuple(hand),1,(),seat,Random(0))
                    self.assertEqual(got,charter_action(hand,seat,4,mode))
                    self.assertIn(got,hand)
                    self.assertTrue(hand.count(got)>=2 or
                                    seat in CHARTS[4][got-1])
                    first.append(got)
                self.assertLessEqual(max(Counter(first).values()),2)

    def test_original_full_game_and_selfconsistent_true_private_support(self):
        for mode in MODES:
            plans=0
            for j in range(16):
                seed=3200190400+j
                hands=deal(4,Random(seed))
                won,hist=play(hands,H319CoherentFour(mode),
                              Random(seed+10000000),trace=True,cards_per_turn=1)
                weak,raw=play(hands,H319Opening(mode),Random(seed+10000000),
                               trace=True,cards_per_turn=1)
                self.assertEqual(hist[:6],raw[:6])
                self.assertEqual(independent_replay(hands,hist)>10,won)
                self.assertEqual(independent_replay(hands,raw)>10,weak)
                for turn,(_,moves,_) in enumerate(hist):
                    expected=(0,1,2,3) if turn<7 else (0,1)
                    self.assertEqual(tuple(s for s,_ in moves),expected)
                if len(hist)<7: continue
                plans+=1
                public=hist[:6]
                tables,meta=h319_plan(public,mode)
                self.assertGreater(meta[0],0)
                left=[list(h) for h in hands]
                for _,moves,_ in public:
                    for seat,v in moves:left[seat].remove(v)
                self.assertEqual(tuple(map(len,left)),(2,2,1,1))
                for seat in (0,1):
                    own=tuple(sorted(left[seat]))
                    self.assertTrue(compatible(public,seat,own,H319Opening(mode)))
                    self.assertIn(own,tables[seat])
                    self.assertIn(tables[seat][own],own)
            self.assertGreater(plans,0)

    def test_short_original_seeded_cohorts(self):
        for mode in MODES:
            report=cohort(SEEDS[0],mode,3,audit=3)
            self.assertTrue(report["all_rank_first_round_triple_firewall"])
            self.assertEqual(report["players"],4)
            self.assertTrue(report["independently_replayed_every_original_game"])
            self.assertFalse(report["untouched_championship_holdouts_used"])
        with self.assertRaises(ValueError):
            cohort(SEEDS[0]+1,MODES[0],2,audit=2)


if __name__=="__main__":
    unittest.main()
