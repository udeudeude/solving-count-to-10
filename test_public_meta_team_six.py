"""Legal-information boundary and exact-value selection skeptics."""
import unittest
from random import Random

from game import deal, play
from evolved_codebook import BookSix
from joint_three_six import public_three_plan
from public_meta_team_six import (
    MODES, BestPublicNominationSix, best_public_nomination)
from third_six import ThirdSix
from final_round_reservation import independent_replay


class PublicMetaTeamSixTests(unittest.TestCase):
    def histories(self):
        for seed in range(95090000,95090020):
            hands=deal(6,Random(seed))
            _,history=play(hands,BookSix(),trace=True,cards_per_turn=1)
            if len(history)>3:
                yield hands,history[:3]

    def test_model_expected_noninferiority_and_equal_posterior(self):
        seen=0
        for _,history in self.histories():
            mode,seats,plan,diag=best_public_nomination(history)
            value,mass,fixed,third,options=diag
            self.assertGreaterEqual(value,fixed)
            self.assertGreaterEqual(fixed,third)
            self.assertEqual(tuple(name for name,_ in options),MODES)
            self.assertEqual(value,max(v for _,v in options))
            self.assertEqual(len(set(seats)),3)
            for m in MODES:
                s,p,d=public_three_plan(history,m)
                self.assertEqual(next(v for name,v in options if name==m),
                                 d[2])
                self.assertEqual(d[3],mass)
            if mass:
                self.assertIn(mode,MODES)
                for p,mapping in plan.items():
                    self.assertIn(p,seats)
                    self.assertTrue(all(choice in pair for pair,choice
                                        in mapping.items()))
                seen+=1
        self.assertGreater(seen,0)

    def test_public_selection_does_not_receive_any_private_hand(self):
        for hands,history in self.histories():
            mode,seats,plan,diag=best_public_nomination(history)
            self.assertEqual((mode,seats,plan,diag),
                             best_public_nomination(tuple(history)))
            for p in range(6):
                left=list(hands[p])
                for _,moves,_ in history:
                    left.remove(dict(moves)[p])
                if len(set(left))<2:
                    continue
                expected=plan.get(p,{}).get(tuple(sorted(left)),
                           BookSix()(tuple(left),history[-1][2],
                                     history,p,Random(0)))
                found=BestPublicNominationSix()(
                    tuple(left),history[-1][2],history,p,Random(0))
                self.assertEqual(expected,found)

    def test_independent_one_card_replay_and_same_opening(self):
        for seed in range(95090100,95090114):
            hands=deal(6,Random(seed))
            before,h0=play(hands,ThirdSix(),trace=True,cards_per_turn=1)
            after,h1=play(hands,BestPublicNominationSix(),
                          trace=True,cards_per_turn=1)
            self.assertEqual(h0[:3],h1[:3])
            self.assertEqual(before,independent_replay(hands,h0)>10)
            self.assertEqual(after,independent_replay(hands,h1)>10)
            self.assertTrue(all(len(moves)==6 for _,moves,_ in h1))

    def test_frozen_mode_guard(self):
        with self.assertRaises(ValueError):
            BestPublicNominationSix(("productive",))
        with self.assertRaises(ValueError):
            best_public_nomination((), MODES)
        with self.assertRaises(ValueError):
            BestPublicNominationSix(("fixed","fixed"))


if __name__=="__main__":
    unittest.main()
