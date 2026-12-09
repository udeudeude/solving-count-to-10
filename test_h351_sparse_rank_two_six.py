"""Independent skeptical checks for H351 rank-two sparse physical game."""
import unittest
from collections import Counter
from itertools import combinations_with_replacement
from random import Random

from game import deal,play
from final_round_reservation import independent_replay
from exact_belief import prior_play_compatible
from h348_single_nominee_safe_chart_six import first_card as h348_first_card
from h350_joint_nominee_geometry import TOTAL,exact_joint
from h351_sparse_rank_two_six import (
    CHART,STARTS,GAMES,allowed_values,first_card,
    H351Opening,H351CoherentSix,h351_plan,cohort)


class H351IndependentSkeptic(unittest.TestCase):
    def test_sparse_chart_covers_every_physical_private_original_hand(self):
        self.assertEqual(len(CHART),5)
        self.assertEqual(CHART[0],(0,))
        self.assertEqual(CHART[1],(1,))
        for seat in range(6):
            self.assertTrue(any(seat in row for row in CHART))
            tested=0
            for hand in combinations_with_replacement(range(1,11),5):
                if any(hand.count(v)>3 for v in set(hand)):
                    continue
                allowed=allowed_values(hand,seat)
                self.assertTrue(allowed,(seat,hand))
                chosen=first_card(hand,seat)
                self.assertIn(chosen,allowed)
                self.assertIn(chosen,hand)
                copies=hand.count(1)
                self.assertEqual(chosen==1,
                    copies>=2 or (copies==1 and seat==0))
                if chosen!=1:
                    rank2_claim=(hand.count(2)>=2 or
                                 (hand.count(2)==1 and seat==1))
                    self.assertEqual(chosen==2,rank2_claim)
                # H348 & H351 retain EXACT same rank1 own-hand charter.
                self.assertEqual(chosen==1,
                                 h348_first_card(hand,seat,"promote2")==1)
                tested+=1
            self.assertEqual(tested,1902)

    def test_joint_original_rank1_rank2_exact_prior_not_outcomes(self):
        one=exact_joint(6,0,(1,))
        two=exact_joint(6,0,(1,4))
        self.assertEqual(TOTAL,11_875_500)
        self.assertEqual(one["both_unique"],4_449_000)
        self.assertEqual(two["both_unique"],4_644_750)
        self.assertEqual(one["rank2_double"],637_000)
        self.assertEqual(two["rank2_double"],2_594_500)

    def test_original_physical_replay_and_new_posterior_support(self):
        reaches=0
        for i in range(12):
            seed=13953000000+i
            physical=deal(6,Random(seed))
            won,history=play(physical,H351CoherentSix(),
                             Random(seed+10_000_000),cards_per_turn=1,trace=True)
            self.assertEqual(independent_replay(physical,history)>10,won)
            self.assertLessEqual(len(history),5)
            self.assertTrue(all(tuple(seat for seat,_ in moves)==tuple(range(6))
                                for _,moves,_ in history))
            self.assertTrue(all(Counter(v for _,v in history[0][1])[rank]<=2
                                for rank in range(1,6)))
            if len(history)<=3:
                continue
            reaches+=1
            prefix=tuple(history[:3])
            tables,mass,stats=h351_plan(prefix)
            if not tables:
                continue
            self.assertTrue(0<=stats[1]<=stats[2]<=mass)
            remaining=[list(h) for h in physical]
            for _before,moves,_after in prefix:
                for seat,value in moves:
                    remaining[seat].remove(value)
            for seat,hand in enumerate(remaining):
                pair=tuple(sorted(hand))
                self.assertTrue(prior_play_compatible(
                    H351Opening(),pair,prefix,seat))
                self.assertIn(pair,tables[seat])
                self.assertEqual(dict(history[3][1])[seat],tables[seat][pair])
        self.assertGreater(reaches,0)

    def test_guards_and_small_exact_replay(self):
        for invalid in (STARTS[0]+1,STARTS[1]-1):
            with self.assertRaises(ValueError):
                cohort(invalid,2,audit=2)
        with self.assertRaises(ValueError):
            cohort(STARTS[0],GAMES+1,audit=2)
        with self.assertRaises(ValueError):
            h351_plan(())
        tiny=cohort(STARTS[0],2,audit=2)
        self.assertEqual(tiny["games"],2)
        self.assertTrue(tiny["full_independent_replay"])
        self.assertFalse(tiny["untouched_holdouts_consumed"])


if __name__=="__main__":
    unittest.main()
