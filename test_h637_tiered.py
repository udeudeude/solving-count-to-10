"""H637 independent original physical slots and legal one-card checks."""
import unittest
from collections import Counter
from itertools import combinations
from math import comb
from random import Random
from h637_original_slot_weights import SIZES,private_hands
from h637_tiered_filler_information import analyze,first_action
from h637_original_opening_census import cohort,COHORTS
class Tests(unittest.TestCase):
    def test_original_multisets(self):
        for h in (5,6,7,8):
            self.assertEqual(sum(w for _,w in private_hands(h)),comb(30,h))
            self.assertTrue(all(sum(c)==h and max(c)<=3 for c,_ in private_hands(h)))
    def test_independent_literal_six_slots(self):
        deck=[r for r in range(1,11) for _ in range(3)]
        for mode in ('low','high','alternating'):
            weighted=Counter()
            for c,w in private_hands(5):
                a=first_action(c,2,6,mode)
                weighted[a,c[3]-int(a==4)]+=w
            actual=Counter()
            for slots in combinations(range(30),5):
                c=Counter(deck[j] for j in slots)
                v=tuple(c[r] for r in range(1,11))
                a=first_action(v,2,6,mode)
                actual[a,c[4]-int(a==4)]+=1
            self.assertEqual(actual,weighted)
            self.assertEqual(sum(actual.values()),142506)
    def test_legality_every_possible_original_private_hand(self):
        for n in (4,5,6):
            for s,size in enumerate(SIZES[n]):
                for counts,w in private_hands(size):
                    for mode in ('low','high','alternating'):
                        a=first_action(counts,s,n,mode)
                        self.assertGreater(counts[a-1],0)
    def test_exact_information_bounds(self):
        for n in (4,5,6):
            d={m:analyze(n,m) for m in ('low','high','alternating')}
            self.assertGreater(d['low']['mean_ranks_4_to_7'],d['alternating']['mean_ranks_4_to_7'])
            self.assertGreater(d['alternating']['mean_ranks_4_to_7'],d['high']['mean_ranks_4_to_7'])
            self.assertTrue(all(x>=0 for x in d['alternating']['rank_bits'].values()))
    def test_legal_original_whole_game_replay(self):
        from game import deal,play,lowest_useful
        from final_round_reservation import independent_replay
        for n in (4,5,6):
            for mode in ('low','high','alternating'):
                for j in range(30):
                    hands=deal(n,Random(20643500000+n*1000+j))
                    def policy(hand,target,history,seat,rng):
                        if not history:
                            c=tuple(hand.count(v) for v in range(1,11))
                            return first_action(c,seat,n,mode)
                        return lowest_useful(hand,target,history,seat,rng)
                    won,hist=play(hands,policy,Random(j),trace=True,cards_per_turn=1)
                    self.assertEqual(independent_replay(hands,hist)>10,won)
                    self.assertLessEqual(len(hist),{4:7,5:6,6:5}[n])
                    self.assertTrue(all(len(moves)==n for _t,moves,_after in hist))
    def test_same_deal_first_three_invariant(self):
        for n in (4,5,6):
            z=cohort(n,COHORTS[0],300)
            self.assertEqual(len({z['stats'][m]['through3'] for m in ('low','high','alternating')}),1)
            self.assertEqual(z['pairs']['alternating_vs_low']['through3']['a_only'],0)
            self.assertEqual(z['pairs']['alternating_vs_low']['through3']['b_only'],0)
if __name__=='__main__':
    unittest.main()
