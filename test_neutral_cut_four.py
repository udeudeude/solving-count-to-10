"""Physical checks and intentionally near-future private cut witnesses."""
import unittest
from random import Random

from neutral_cut_four import NeutralCutFour, policies
from game import deal, play
from final_round_reservation import independent_replay


class FixedSix:
    def __call__(self, hand, target, history, player, rng):
        return 6 if 6 in hand else min(hand)


class TestNeutralCutFour(unittest.TestCase):
    def test_inference_neutral_successor_replacement(self):
        hist = ((3, ((0,4),(1,4),(2,6),(3,6)), 3),)
        policy=NeutralCutFour(FixedSix())
        self.assertEqual(policy((4,6,7),3,hist,0,Random(0)),4)
        self.assertEqual(policy((6,7),3,hist,0,Random(0)),6)

    def test_physical_no_regrets_and_absences(self):
        p=policies()
        for seed in range(418400000,418400140):
            hands=deal(4,Random(seed))
            wins={}
            for name in ("sound","neutral_cut"):
                result,trace=play(hands,p[name],Random(seed+10_000_000),
                                  trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(hands,trace)>10,result)
                rem=[list(h) for h in hands]
                decoder=(p[name].base.base.base.baseline
                         if name=="neutral_cut" else p[name].base.base.baseline)
                for rnd,(_,moves,_) in enumerate(trace):
                    for seat,val in moves: rem[seat].remove(val)
                    absent=decoder.public_absences(trace[:rnd+1])
                    for seat,hand in enumerate(rem):
                        self.assertFalse(set(hand)&absent[seat],(name,seed,rnd,seat))
                wins[name]=result
            self.assertFalse(wins["sound"] and not wins["neutral_cut"])


if __name__=="__main__":
    unittest.main()
