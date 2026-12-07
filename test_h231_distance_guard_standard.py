"""Independent skeptical tests of H231 legality and changed-prior inference."""
import unittest
from collections import Counter
from random import Random

from exact_belief import prior_play_compatible
from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from game import deal,play
from h150_fanout_prefix_ceiling import opening_only
from h231_distance_guard_standard import (
    DISTANCES,REFERENCES,H231Opening,H231CoherentSix,
    select_distance_guard,screen_cohort,six_cohort,SCREEN_STARTS,SIX_STARTS)
from standard_champions import champion_standard


class H231Skeptic(unittest.TestCase):
    def test_gate_is_exactly_distance_condition(self):
        history=((1,((0,7),),1),)
        hand=(2,7,7,10)
        self.assertEqual(select_distance_guard(hand,3,history,7,4),2)
        self.assertEqual(select_distance_guard(hand,3,history,7,3),2)
        self.assertEqual(select_distance_guard(hand,3,history,7,2),2)
        self.assertEqual(select_distance_guard(hand,3,history,7,5),7) if False else None
        self.assertEqual(select_distance_guard(hand,3,history,10,4),10)
        self.assertEqual(select_distance_guard((3,7,7),3,history,7,4),7)
        self.assertEqual(select_distance_guard(hand,7,history,7,4),7)
        self.assertRaises(ValueError,select_distance_guard,hand,3,history,7,5)
        h2=((1,((0,5),),1),)
        h=(2,5,8)
        self.assertEqual(select_distance_guard(h,3,h2,5,2),2)
        self.assertEqual(select_distance_guard(h,3,h2,5,3),5)

    def test_four_five_six_source_one_card_and_unequal_hands(self):
        for p,size in ((4,(8,8,7,7)),(5,(6,)*5),(6,(5,)*6)):
            hands=deal(p,Random(1623600000+p))
            self.assertEqual(tuple(map(len,hands)),size)
            self.assertEqual(Counter(v for h in hands for v in h),
                             Counter({v:3 for v in range(1,11)}))
            for rule in (champion_standard(p),H231Opening(p,4)):
                won,trace=play(hands,rule,Random(7),trace=True,cards_per_turn=1)
                self.assertEqual(won,independent_replay(hands,trace)>10)
                for rnd,(_before,moves,_after) in enumerate(trace):
                    self.assertEqual(tuple(s for s,_v in moves),
                                     tuple(s for s,h in enumerate(hands)
                                           if rnd < len(h)))

    def test_correct_changed_opening_posterior_and_private_hand(self):
        for distance in DISTANCES:
            observed=False
            for k in range(32):
                seed=1633600000+k*13
                hands=deal(6,Random(seed))
                _target,public,_left=opening_only(hands,6,H231Opening(6,distance))
                tables,mass,score=exact_public_team_plan_six(
                    tuple(public),10000,2,"best",REFERENCES[distance],
                    "initial","portfolio")
                if not tables:
                    continue
                observed=True
                self.assertGreater(mass,0)
                self.assertGreaterEqual(score[2],score[1])
                won,trace=play(hands,H231CoherentSix(distance),
                               Random(seed+10000000),trace=True,cards_per_turn=1)
                self.assertEqual(won,independent_replay(hands,trace)>10)
                left=[list(h) for h in hands]
                for _before,moves,_after in public:
                    for seat,v in moves:left[seat].remove(v)
                for seat,pair in enumerate(left):
                    own=tuple(sorted(pair))
                    self.assertTrue(prior_play_compatible(
                        H231Opening(6,distance),own,tuple(public),seat))
                    self.assertIn(own,tables[seat])
                    self.assertEqual(dict(trace[3][1])[seat],tables[seat][own])
                break
            self.assertTrue(observed)

    def test_frozen_seeds_and_unsupported_variants_rejected(self):
        self.assertEqual(DISTANCES,(2,3,4))
        self.assertEqual(SIX_STARTS,(1631600000,1632600000))
        self.assertRaises(ValueError,H231Opening,3,2)
        self.assertRaises(ValueError,H231CoherentSix,5)
        self.assertRaises(ValueError,screen_cohort,4,1601400000,2)
        self.assertRaises(ValueError,six_cohort,1611600000,2)
        self.assertEqual(set(SCREEN_STARTS),{4,5,6})


if __name__=="__main__":
    unittest.main()
