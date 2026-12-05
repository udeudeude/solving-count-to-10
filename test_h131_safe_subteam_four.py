"""H131 public formal safety synthesis: skeptical independently source replayed."""
import unittest
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h128_four_true_prior import frozen_h110_four, plan
from h130_public_safety_four import CertifiedFourTeam, certified_public_plan
from h131_safe_subteam_four import SafeSubteamFour, safe_subteam_plan


class H131FormalShieldTests(unittest.TestCase):
    def test_vetoed_prefix_synthesizes_pointwise_safe_policy(self):
        vetoed=0
        rescued_public_veto=0
        for seed in range(833400000,833400400):
            hands=deal(4,Random(seed))
            old,hist=play(hands,frozen_h110_four(),trace=True,cards_per_turn=1)
            if len(hist)<=6:continue
            prefix=hist[:6]
            h130,_ = certified_public_plan(prefix)
            candidate,diagnostics = safe_subteam_plan(prefix,12)
            if h130 is not None:
                self.assertEqual(candidate,h130)
                continue
            vetoed+=1
            flipcount, masks, worlds, oldmass, safe_mass, old_losses, chosen=diagnostics
            self.assertGreater(old_losses,0)
            self.assertGreaterEqual(safe_mass,oldmass)
            self.assertGreaterEqual(worlds,0)
            self.assertLessEqual(chosen,flipcount)
            if candidate is not None:
                rescued_public_veto+=1
                self.assertGreater(safe_mass,oldmass)
            challenger_won,trace=play(hands,SafeSubteamFour(),
                                      Random(seed+10000000),trace=True,cards_per_turn=1)
            self.assertEqual(prefix,trace[:6])
            self.assertFalse(old and not challenger_won)
            self.assertEqual((independent_replay(hands,trace)>10),challenger_won)
        self.assertGreaterEqual(vetoed,3)

    def test_private_hand_only_and_source_original_engine(self):
        for seed in range(836400000,836400025):
            hands=deal(4,Random(seed))
            old,trace=play(hands,frozen_h110_four(),trace=True,cards_per_turn=1)
            new,newtrace=play(hands,SafeSubteamFour(),
                    Random(seed+10000000),trace=True,cards_per_turn=1)
            self.assertFalse(old and not new)
            self.assertEqual(trace[:6],newtrace[:6])
            self.assertEqual((independent_replay(hands,newtrace)>10),new)
            if len(trace)>6:
                prefix=trace[:6]
                table,_=safe_subteam_plan(prefix,12)
                for seat in (0,1):
                    left=list(hands[seat])
                    for _t,moves,_a in prefix:
                        left.remove(dict(moves)[seat])
                    own=tuple(left)
                    policy=SafeSubteamFour()
                    self.assertEqual(
                        policy(own,prefix[-1][2],prefix,seat,Random(1)),
                        policy(tuple(reversed(own)),prefix[-1][2],prefix,seat,Random(37)))
                    self.assertIn(policy(own,prefix[-1][2],prefix,seat,Random(1)),own)

    def test_caps_and_validation(self):
        with self.assertRaises(ValueError):
            SafeSubteamFour(0)
        with self.assertRaises(ValueError):
            SafeSubteamFour(17)
        with self.assertRaises(ValueError):
            safe_subteam_plan((),12)
        with self.assertRaises(ValueError):
            safe_subteam_plan((),0)


if __name__=="__main__":
    unittest.main()
