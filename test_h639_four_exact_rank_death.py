"""Independent original-card construction and FOUR seven-round physical replay."""
import unittest
from collections import Counter
from random import Random
from h639_four_exact_rank_death import audit,exact_witness
from h637_tiered_filler_information import first_action
class Tests(unittest.TestCase):
    def test_exact_28_pattern_per_mode(self):
        r=audit()
        self.assertEqual({m:r[m]['possible'] for m in r},
                         {'low':8,'high':8,'alternating':7})
        self.assertEqual(r['alternating']['by_rank'],
                         {4:0,5:1,6:2,7:2,8:2,9:0,10:0})
        self.assertEqual(r['low']['by_rank'],
                         {4:4,5:4,6:0,7:0,8:0,9:0,10:0})
        self.assertEqual(r['high']['by_rank'],
                         {4:0,5:0,6:0,7:0,8:0,9:4,10:4})
    def test_pointwise_counterexample_zero_sample_is_not_guarantee(self):
        z=exact_witness(5,(0,2,3),'alternating')
        self.assertEqual(z['actions'],(5,1,5,5))
        self.assertEqual(tuple(sum(h) for h in z['hands']),(8,8,7,7))
        self.assertEqual(tuple(sum(h[r] for h in z['hands']) for r in range(10)),(3,)*10)
        for s,counts in enumerate(z['hands']):
            self.assertEqual(first_action(counts,s,4,'alternating'),z['actions'][s])
    def test_original_full_game_irreversible_rank_five_loss(self):
        from game import play,lowest_useful
        from final_round_reservation import independent_replay
        z=exact_witness(5,(0,2,3),'alternating')
        hands=[[v for v,c in enumerate(counts,1) for _ in range(c)]
               for counts in z['hands']]
        def policy(hand,target,hist,seat,rng):
            if not hist:
                c=tuple(hand.count(v) for v in range(1,11))
                return first_action(c,seat,4,'alternating')
            return lowest_useful(hand,target,hist,seat,rng)
        won,hist=play(hands,policy,Random(0),cards_per_turn=1,trace=True)
        self.assertFalse(won)
        self.assertEqual(hist[0][1],tuple(enumerate((5,1,5,5))))
        self.assertEqual(hist[0][2],2)
        self.assertEqual(len(hist),7)
        self.assertEqual(independent_replay(hands,hist)>10,won)
        self.assertEqual(sum(v==5 for _,moves,_ in hist for _,v in moves),3)
if __name__=='__main__':
    unittest.main()
