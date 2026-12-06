"""Independent skeptical H189 source checks for modified FOUR posterior."""
import unittest
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from h128_four_true_prior import compatible
from h186_count_certificate_standard import CountCertificateCharter
from h189_count_four import (
    MODES,H189CountFour,h189_count_four_plan)
from standard_champions import champion_standard


class H189Skeptic(unittest.TestCase):
    def test_true_deal_supported_by_changed_opening(self):
        for mode in MODES:
            for i in range(15):
                seed=1005900000+1000*MODES.index(mode)+i
                physical=deal(4,Random(seed))
                old,opening=play(physical,CountCertificateCharter(4,mode),
                                 Random(seed+10000000),trace=True)
                if len(opening)<=6:continue
                prefix=opening[:6]
                residual=[list(h) for h in physical]
                for _t,moves,_a in prefix:
                    for seat,value in moves:residual[seat].remove(value)
                self.assertEqual(tuple(map(len,residual)),(2,2,1,1))
                for seat in range(4):
                    self.assertTrue(compatible(
                        prefix,seat,tuple(sorted(residual[seat])),
                        CountCertificateCharter(4,mode)))
                tables,info=h189_count_four_plan(prefix,mode,2)
                before,after,mass,worlds,flips=info
                self.assertTrue(0<=before<=after<=mass and worlds>=1)
                for seat in (0,1):
                    self.assertIn(tuple(sorted(residual[seat])),tables[seat])
                win,trace=play(physical,H189CountFour(mode,2),
                                Random(seed+10000000),trace=True)
                self.assertEqual(trace[:6],prefix)
                self.assertEqual(independent_replay(physical,trace)>10,win)
                for seat in (0,1):
                    pair=tuple(sorted(residual[seat]))
                    self.assertEqual(dict(trace[6][1])[seat],
                                     tables[seat][pair])

    def test_bad_mode_and_wrong_public_history_rejected(self):
        with self.assertRaises(ValueError):
            H189CountFour("secret")
        with self.assertRaises(ValueError):
            h189_count_four_plan((), "count_rotate_certificate")
        with self.assertRaises(ValueError):
            h189_count_four_plan((), "secret")

    def test_original_champion_not_mutated(self):
        physical=deal(4,Random(1005900999))
        a=play(physical,champion_standard(4),Random(1005900999+10000000))
        b=play(physical,champion_standard(4),Random(1005900999+10000000))
        self.assertEqual(a,b)


if __name__=="__main__":
    unittest.main()
