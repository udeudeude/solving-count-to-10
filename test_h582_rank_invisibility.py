"""Skeptical H582 tests against independent exact code and canonical original game."""
from collections import Counter
from random import Random
import unittest
from game import deal, play
from h579_balanced_backbone import construct as h579
from h580_rank_window_certificate import find_cap3_representatives
from h582_rank_invisibility import (
    WITNESS,eligible_pairs,colorful_matching,profile_census,
    replay,open_hand_schedule,verify_witness)

class H582SkepticalTests(unittest.TestCase):
    def test_physical_deck_and_three_abundant_menus(self):
        self.assertEqual(Counter(r for h in WITNESS for r in h),
                         Counter({r:3 for r in range(1,11)}))
        menus=[eligible_pairs(h) for h in WITNESS]
        self.assertEqual(list(map(len,menus)),[3,15,15,3,3])
        self.assertEqual({r for m in menus for p in m for r in p},
                         set(range(1,11))-{7})
        self.assertEqual(sum(7 in h for h in WITNESS),3)
        for hand,menu in zip(WITNESS,menus):
            original=Counter(hand)
            for a,b in menu:
                self.assertNotEqual(a,b)
                after=original.copy()
                after[a]-=1
                after[b]-=1
                self.assertTrue(all(sum(after[r] for r in range(t,t+3))<=3
                                    for t in range(1,9)))
    def test_two_independent_exact_cap3_matching_algorithms_agree(self):
        options=[eligible_pairs(h) for h in WITNESS]
        self.assertIsNone(colorful_matching(options))
        self.assertIsNone(find_cap3_representatives(WITNESS))
        for seed in range(150):
            h=deal(5,Random(582090000+seed))
            self.assertEqual(colorful_matching([eligible_pairs(x) for x in h]) is not None,
                             find_cap3_representatives(h) is not None)
    def test_unrestricted_actual_standard_five_game_wins(self):
        rows,owners,times=open_hand_schedule(WITNESS)
        self.assertEqual(len(rows),6)
        self.assertTrue(replay(WITNESS,rows))
        self.assertEqual(len(set(owners)),5)
        self.assertEqual(Counter(owners),Counter({s:2 for s in range(5)}))
        actual,history=play(WITNESS,
            lambda hand,target,history,player,rng:rows[len(history)][player],
            Random(0),trace=True,cards_per_turn=1)
        self.assertTrue(actual)
        self.assertEqual(len(history),6)
        self.assertEqual(history[-1][2],11)
        self.assertIsNotNone(h579(WITNESS))
        self.assertEqual(verify_witness()['unclaimable_rank'],7)
    def test_independent_exact_weighted_profile_census(self):
        stats=profile_census()
        self.assertEqual([stats[r]['eligible_but_rank_invisible']
                          for r in range(1,11)],
                         [2520,2160,1800,1800,1800,1800,1800,1800,2160,2520])
        self.assertEqual([stats[r]['no_local_pair'] for r in range(1,11)],
                         [83,165,247,247,247,247,247,247,165,83])
        for r in range(1,11):
            self.assertEqual(stats[r]['present'],297765)
            self.assertEqual(sum(stats[r].values())-stats[r]['present'],297765)
    def test_one_card_four_five_six_rounds_not_two_card_play(self):
        for n,R,sizes in ((4,7,(8,8,7,7)),(5,6,(6,)*5),(6,5,(5,)*6)):
            hands=deal(n,Random(582100000+n))
            self.assertEqual(tuple(map(len,hands)),sizes)
            won,hist=play(hands,lambda h,t,p,s,r:min(h),
                          Random(0),trace=True,cards_per_turn=1)
            self.assertLessEqual(len(hist),R)
            self.assertTrue(all(len(moves)==n for _,moves,_ in hist))
            self.assertEqual(won,hist[-1][2]==11)

if __name__=='__main__':unittest.main()
