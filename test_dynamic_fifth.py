"""Skeptical public-seat FIVE nomination tests, original one-card engine."""
import unittest
from random import Random
from game import deal,play
from dynamic_fifth import MODES,DynamicFifth,public_seat_five
from policy_conditioned_posterior import (
    actual_shield,ConditionedFifth,PolicyConditionedPosterior)
from final_round_reservation import independent_replay


class DynamicFifthTests(unittest.TestCase):
    def test_public_role_selection_is_private_hand_independent(self):
        base=actual_shield(5)
        for seed in (434500058,434500177,494500194):
            hands=deal(5,Random(seed))
            _,trace=play(hands,base,Random(seed+10_000_000),
                         trace=True,cards_per_turn=1)
            prefix=trace[:4]
            self.assertEqual(len(prefix),4)
            for mode in MODES:
                seat=public_seat_five(prefix,mode)
                self.assertIn(seat,range(5))
                self.assertEqual(seat,public_seat_five(prefix,mode))
        with self.assertRaises(ValueError):
            DynamicFifth(base,"read_other_hands")
        with self.assertRaises(ValueError):
            public_seat_five((),"fifth")

    def test_fifth_selection_equals_exact_frozen_champion(self):
        base=actual_shield(5)
        for seed in (434500058,434500177,494500194):
            physical=deal(5,Random(seed))
            a=play(physical,ConditionedFifth(base),Random(seed+10_000_000),
                   trace=True,cards_per_turn=1)
            b=play(physical,DynamicFifth(base,"fifth"),
                   Random(seed+10_000_000),trace=True,cards_per_turn=1)
            self.assertEqual(a,b)
            self.assertEqual((independent_replay(physical,b[1])>10),b[0])
            self.assertTrue(all(tuple(p for p,_ in moves)==tuple(range(5))
                                for _,moves,_ in b[1]))

    def test_changed_seats_use_correct_physical_posterior(self):
        base=actual_shield(5)
        for seed in (434500058,494500194):
            physical=deal(5,Random(seed))
            _,h=play(physical,base,Random(seed+10_000_000),
                     trace=True,cards_per_turn=1)
            prefix=h[:4]
            self.assertEqual(len(prefix),4)
            remaining=[list(hand) for hand in physical]
            for _,moves,_ in prefix:
                for p,v in moves:remaining[p].remove(v)
            self.assertTrue(all(len(pair)==2 for pair in remaining))
            for mode in MODES:
                p=public_seat_five(prefix,mode)
                model=PolicyConditionedPosterior(
                    5,base,remaining[p],prefix,p)
                self.assertTrue(model.supports(remaining))
                self.assertGreater(model.total,0)
                chosen=DynamicFifth(base,mode)(
                    tuple(remaining[p]),prefix[-1][2],prefix,p,Random(0))
                self.assertIn(chosen,remaining[p])


if __name__=="__main__":
    unittest.main()
