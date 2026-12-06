"""Original-deal skeptic and private-information invariants for H171."""
import unittest
from random import Random
from game import deal,play
from h150_fanout_prefix_ceiling import opening_only
from h170_opening_repair_radius import modified_prefix
from h171_first_round_scout import MODES,Scout,feature,action,train
from standard_champions import champion_standard

class H171Tests(unittest.TestCase):
    def test_every_alternative_is_owned_and_order_invariant(self):
        for n in (4,5,6):
            original=champion_standard(n)
            for i in range(100):
                hands=deal(n,Random(991000000+n*100+i))
                for seat,hand in enumerate(hands):
                    normal=original(tuple(hand),1,(),seat,Random(0))
                    self.assertIn(normal,hand)
                    self.assertEqual(len(feature(hand,normal)),3)
                    for mode in MODES:
                        candidate=action(hand,normal,mode)
                        self.assertIn(candidate,hand)
                        self.assertEqual(candidate,
                                         action(list(reversed(hand)),normal,mode))
            self.assertEqual(tuple(map(len,deal(n,Random(8)))),
                (8,8,7,7) if n==4 else (30//n,)*n)
    def test_first_seat_only_and_physical_replay(self):
        for n in (4,5,6):
            champion=champion_standard(n)
            for i in range(10):
                hands=deal(n,Random(992000000+n*100+i))
                first=champion(tuple(hands[0]),1,(),0,Random(0))
                for mode in ("target","far_spare","high_future"):
                    scout=Scout(n,{},mode)
                    changed=opening_only(hands,n,scout)
                    selected=action(hands[0],first,mode)
                    expected=modified_prefix(hands,n,champion,
                        ((0,0,selected),) if selected!=first else ())
                    self.assertEqual(changed,expected)
                    won,trace=play(hands,scout,Random(0),trace=True)
                    self.assertEqual(trace[:len(changed[1])],changed[1])
                    self.assertIsInstance(won,bool)
    def test_private_recommendation_independent_of_other_deals(self):
        for n in (4,5,6):
            hand=deal(n,Random(n+123))[0]
            normal=champion_standard(n)(tuple(hand),1,(),0,Random(0))
            for mode in MODES:
                scout=Scout(n,{feature(hand,normal):mode})
                self.assertEqual(
                    {scout(tuple(hand),1,(),0,Random(i)) for i in range(10)},
                    {action(hand,normal,mode)})
    def test_training_is_reproducible(self):
        for n in (4,5,6):
            a=train(n,993000000+n*100,50,6)
            b=train(n,993000000+n*100,50,6)
            self.assertEqual(a,b)
            for mapping in a[:2]:
                self.assertTrue(set(mapping.values()).issubset(MODES))
if __name__=="__main__":
    unittest.main()
