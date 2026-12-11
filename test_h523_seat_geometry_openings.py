"""H523 skeptical original-physical and completely private claimant tests."""
import unittest
from collections import Counter
from random import Random
from fractions import Fraction
from game import deal,play
from h519_tri_rank_safe_filler import independent_physical
from h522_exact_three_rank_nominee import (
    HAND_SIZES,sequential_probability,FOUR_OPTIMAL)
from h523_seat_geometry_openings import (
    BLOCKS,MODES,GROUPS,METRICS,private_first_card,opening,trial)

class H523Tests(unittest.TestCase):
    def test_exact_four_role_prediction(self):
        self.assertEqual(GROUPS[4]["front_single"],FOUR_OPTIMAL)
        self.assertEqual(
            sequential_probability(HAND_SIZES[4],FOUR_OPTIMAL),
            Fraction(1918342,8254125))
        self.assertEqual(
            sequential_probability(HAND_SIZES[4],GROUPS[4]["back_single"]),
            Fraction(13150193,71535750))

    def test_no_hidden_hands_could_be_used(self):
        for n in (4,5,6):
            for mode,groups in GROUPS[n].items():
                seats=sorted(s for g in groups for s in g)
                self.assertEqual(seats,list(range(n)))
                for seed in range(34):
                    hands=deal(n,Random(20410300000+n*100+seed))
                    moves=opening(hands,n,seed,mode)
                    self.assertEqual(tuple(s for s,_ in moves),tuple(range(n)))
                    for s,card in moves:
                        self.assertEqual(
                            private_first_card(tuple(hands[s]),s,n,groups),
                            card)
                        self.assertIn(card,hands[s])
                        own=tuple(hands[s])
                        # Pure function cannot see altered opponents.
                        self.assertEqual(
                            private_first_card(own,s,n,groups),
                            card)
                    metric,t,doomed=independent_physical(hands,moves)
                    self.assertEqual(metric["public_necessary_rank_death"],
                                     int(bool(doomed)))
                    self.assertGreaterEqual(t,1)

    def test_original_complete_engine_round_limits_and_source_invariants(self):
        for n in (4,5,6):
            hands=deal(n,Random(BLOCKS[n][0]))
            self.assertEqual(tuple(map(len,hands)),
                             (8,8,7,7) if n==4 else (30//n,)*n)
            self.assertEqual(Counter(c for h in hands for c in h),
                             Counter({v:3 for v in range(1,11)}))
            for mode in MODES:
                moves=opening(hands,n,BLOCKS[n][0],mode)
                def policy(hand,target,history,seat,rng):
                    return dict(moves)[seat] if not history else min(hand)
                won,hist=play(hands,policy,Random(13),cards_per_turn=1,trace=True)
                self.assertTrue(won or len(hist)==min(map(len,hands)))
                self.assertEqual(hist[0][1],moves)
                self.assertEqual(hist[0][2],independent_physical(hands,moves)[1])
            out=trial(n,BLOCKS[n][0],2)
            for mode in MODES:
                for k in METRICS:
                    self.assertEqual(sum(bytes.fromhex(out["flags_hex"][mode][k])),
                                     out["metrics"][mode][k])
            with self.assertRaises(ValueError):
                trial(n,BLOCKS[n][0]+1,2)
        with self.assertRaises(ValueError):
            private_first_card((4,),0,3,((0,),))

if __name__=="__main__":
    unittest.main()
