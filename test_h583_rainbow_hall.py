"""Independent physical, numerical, Hall, and original-game tests for H583."""
import unittest
from collections import Counter
from itertools import combinations
from random import Random
from game import deal, play
from h579_balanced_backbone import construct as unrestricted
from h580_rank_window_certificate import find_cap3_representatives
from h583_rainbow_hall import (
    WITNESS, WINNING_ROWS, eligible_pairs, colorful_matching,
    verify_witness, profile_atlas, one_swap_census)

class H583Tests(unittest.TestCase):
    def test_physical_index_enumeration_and_exact_hall(self):
        menus=[]
        for hand in WITNESS:
            direct=set()
            for i,j in combinations(range(6),2):
                if hand[i]==hand[j]:continue
                remain=[r for k,r in enumerate(hand) if k not in (i,j)]
                if all(sum(t<=r<=t+2 for r in remain)<=3 for t in range(1,9)):
                    direct.add(tuple(sorted((hand[i],hand[j]))))
            self.assertEqual(direct,set(eligible_pairs(hand)))
            menus.append(direct)
        self.assertEqual([len(m) for m in menus],[3,3,3,6,3])
        self.assertEqual({r for m in menus for ab in m for r in ab},set(range(1,11)))
        self.assertEqual({r for i in (0,2,3,4) for ab in menus[i] for r in ab},
                         {1,2,3,4,7,8,9})
        self.assertIsNone(colorful_matching(menus))
        self.assertIsNone(find_cap3_representatives(WITNESS))
        self.assertEqual(verify_witness()['targets'],(3,3,4,6,9,11))

    def test_real_original_game_six_round_win(self):
        self.assertEqual(Counter(r for hand in WITNESS for r in hand),
                         Counter({r:3 for r in range(1,11)}))
        won,history=play(WITNESS,lambda hand,target,history,player,rng:
                         WINNING_ROWS[len(history)][player],
                         Random(583),trace=True,cards_per_turn=1)
        self.assertTrue(won)
        self.assertEqual(len(history),6)
        self.assertEqual([after for _,_,after in history],[3,3,4,6,9,11])
        self.assertIsNotNone(unrestricted(WITNESS))

    def test_complete_4455_profile_atlas(self):
        a=profile_atlas()
        self.assertEqual(sum(a['profiles'].values()),4455)
        self.assertEqual(a['physical'],{
            0:665,1:2989,2:324,3:22986,4:2754,5:36693,
            6:68094,7:1458,8:17496,9:83106,10:204120,15:153090})
        self.assertEqual(a['missing_edges'],{0:3192,1:1083,2:174,3:6})

    def test_witness_single_swap_exact_radius(self):
        out=one_swap_census()
        self.assertEqual(sum(out.values()),135)
        self.assertEqual(out[(True,10,3)],105)
        self.assertEqual(out[(False,10,3)],10)

    def test_original_standard_four_five_six(self):
        for players,limit,sizes in ((4,7,(8,8,7,7)),(5,6,(6,)*5),(6,5,(5,)*6)):
            hands=deal(players,Random(583100+players))
            self.assertEqual(tuple(map(len,hands)),sizes)
            _,history=play(hands,lambda hand,target,history,player,rng:min(hand),
                           Random(0),trace=True,cards_per_turn=1)
            self.assertLessEqual(len(history),limit)
            self.assertTrue(all(len(moves)==players for _,moves,_ in history))

if __name__=='__main__':unittest.main()
