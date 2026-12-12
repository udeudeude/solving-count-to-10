"""Independent full-deck audit for H581: local eligibility does NOT imply global matching."""
from collections import Counter
from random import Random
import unittest
from game import play
from h579_balanced_backbone import construct as full_oracle
from h580_rank_window_certificate import find_cap3_representatives
from h581_pair_atlas import hand_good_pairs, exhaustive_hand_profiles, random_stress

WITNESS=((9,3,10,9,3,9),(2,4,4,10,2,2),(5,4,3,5,6,5),
         (1,1,1,8,8,8),(7,6,7,10,6,7))

class Skeptic(unittest.TestCase):
    def test_complete_4455_physical_legal_rank_multiset_atlas(self):
        atlas=exhaustive_hand_profiles()
        self.assertEqual(sum(atlas.values()),4455)
        self.assertEqual(sum(v for (gross,_),v in atlas.items() if gross),73)
        self.assertEqual(sum(v for (gross,_),v in atlas.items() if not gross),4382)
        self.assertEqual(sum(v for (_,pairs),v in atlas.items() if pairs==0),73)

    def test_genuine_global_hall_cut_and_real_legal_original_game_win(self):
        self.assertEqual(Counter(x for h in WITNESS for x in h),
                         Counter({r:3 for r in range(1,11)}))
        opts=[hand_good_pairs(hand) for hand in WITNESS]
        self.assertEqual(opts,[[(3,9),(3,10),(9,10)],[(2,4)],[(4,5)],[(1,8)],[(6,7)]])
        self.assertTrue(all(opts))
        self.assertEqual({x for i in (1,2) for pair in opts[i] for x in pair},
                         {2,4,5})
        # Two players require FOUR distinct rank representatives, but have only THREE.
        self.assertIsNone(find_cap3_representatives(WITNESS))
        got=full_oracle(WITNESS)
        self.assertIsNotNone(got)
        rows=got['rows']
        self.assertEqual(len(rows),6)
        stocks=[Counter(h) for h in WITNESS]
        current=1
        for row in rows:
            self.assertEqual(len(row),5)
            observed=Counter(row)
            for s,rank in enumerate(row):
                self.assertGreater(stocks[s][rank],0)
                stocks[s][rank]-=1
            while current<=10 and observed[current]==1:current+=1
        self.assertEqual(current,11)
        self.assertTrue(all(not sum(stock.values()) for stock in stocks))
        def fixed_row_oracle(hand,target,history,player,rng):
            return rows[len(history)][player]
        won,history=play(WITNESS,fixed_row_oracle,Random(0),trace=True,cards_per_turn=1)
        self.assertTrue(won)
        self.assertLessEqual(len(history),6)

    def test_reproducible_adversarial_search_rejects_naive_local_to_global_claim(self):
        res=random_stress(restarts=15,steps=1500,seed=581012)
        self.assertTrue(res['nongross_counterexamples'])
        for hands in res['nongross_counterexamples']:
            self.assertTrue(all(hand_good_pairs(hand) for hand in hands))
            self.assertIsNone(find_cap3_representatives(hands))

if __name__=='__main__':unittest.main()
