"""H100 predeal legal-choice and source-engine adversarial skepticism."""
import unittest
from random import Random
from contention_protocol_standard import (
    PublicContention,public_permission,cohort)
from standard_champions import champion_standard
from game import deal,play
from final_round_reservation import independent_replay

class Fixed:
    def __init__(self,v):self.value=v
    def __call__(self,hand,target,history,player,rng):return self.value

def history(players,rounds,card=1):
    return tuple((1,tuple((p,card) for p in range(players)),1)
                 for _ in range(rounds))

class PublicContentionTests(unittest.TestCase):
    def test_public_stable_permission_and_extremes(self):
        for n in (4,5,6):
            hist=history(n,{4:5,5:3,6:2}[n])
            a=[public_permission(n,hist,p,1,2) for p in range(n)]
            self.assertEqual(a,[public_permission(n,hist,p,1,2)
                                for p in range(n)])
            self.assertTrue(all(public_permission(n,hist,p,1,1)
                                for p in range(n)))
            self.assertFalse(any(public_permission(n,hist,p,0,1)
                                 for p in range(n)))
    def test_assist_but_never_sacrifice_other_future_last_copy(self):
        hist=history(5,3,1)
        arm=PublicContention(5,Fixed(7),1,1,"assist")
        self.assertEqual(arm((4,7),4,hist,0,Random(0)),4)
        amended=((1,((0,7),(1,7),(2,2),(3,2),(4,3)),1),)+hist[:2]
        self.assertEqual(arm((4,7),4,amended,0,Random(0)),7)
    def test_defer_but_not_last_target_copy(self):
        hist=history(6,2,1)
        arm=PublicContention(6,Fixed(4),0,1,"defer")
        self.assertEqual(arm((2,4),4,hist,0,Random(0)),2)
        amended=((1,((0,4),(1,4),(2,2),(3,2),(4,3),(5,3)),1),)+hist[1:]
        self.assertEqual(arm((2,4),4,amended,0,Random(0)),4)
    def test_no_intervention_after_public_future_exhaustion(self):
        # Actual 20-card prefix drawn without replacement (all values <=3
        # copies): target really reaches 5 and 7 is publicly exhausted.
        hist=((1,((0,1),(1,9),(2,9),(3,2)),3),
              (3,((0,5),(1,2),(2,6),(3,4)),3),
              (3,((0,6),(1,6),(2,7),(3,7)),3),
              (3,((0,7),(1,8),(2,1),(3,10)),3),
              (3,((0,4),(1,3),(2,8),(3,2)),5))
        arm=PublicContention(4,Fixed(9),1,1,"assist")
        self.assertEqual(arm((5,9),5,hist,0,Random(0)),9)
    def test_incompatible_posterior_fallback_is_counted_not_hidden(self):
        class Reject:
            def __call__(self,hand,target,history,player,rng):
                if len(history)>=3:raise AssertionError("incompatible")
                return min(hand)
        arm=PublicContention(6,Reject(),1,2,"assist")
        hist=history(6,3)
        self.assertIn(arm((2,9),4,hist,0,Random(0)),(2,9))
        self.assertEqual(arm.telemetry["incompatible_posterior_fallback"],1)
        strict=PublicContention(6,lambda *args: (_ for _ in ()).throw(
                  AssertionError("real opening bug")),1,2,"assist")
        with self.assertRaisesRegex(AssertionError,"real opening bug"):
            strict((2,9),4,hist[:2],0,Random(0))
    def test_original_game_engine_unequal_hands_and_attributed_plays(self):
        for n in (4,5,6):
            hands=deal(n,Random(811100000+n))
            self.assertEqual(sorted(map(len,hands)),
               sorted([30//n+(j<30%n) for j in range(n)]))
            arm=PublicContention(n,champion_standard(n),1,2,"both")
            won,hist=play(hands,arm,Random(n),cards_per_turn=1,trace=True)
            self.assertEqual(won,independent_replay(hands,hist)>10)
            for r,(_t,moves,_a) in enumerate(hist):
                self.assertEqual(tuple(p for p,_v in moves),
                    tuple(p for p,h in enumerate(hands) if len(h)>r))
if __name__=="__main__":unittest.main()
