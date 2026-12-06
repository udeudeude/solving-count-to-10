"""Independent skeptical support and original-game replay for H188 FIVE."""
import unittest
from random import Random

from exact_belief import prior_play_compatible
from final_round_reservation import independent_replay
from game import deal, play
from h186_count_certificate_standard import CountCertificateCharter
from h188_count_five import (
    MODES, H188CountFive, h188_count_five_plan)
from standard_champions import champion_standard


class H188Skeptic(unittest.TestCase):
    def test_changed_opening_true_private_deals_supported(self):
        for mode in MODES:
            for i in range(13):
                seed=1005800000+1000*MODES.index(mode)+i
                hands=deal(5,Random(seed))
                anon=CountCertificateCharter(5,mode)
                original_win,original=play(hands,anon,Random(seed+10000000),
                                           trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(hands,original)>10,original_win)
                self.assertEqual(tuple(map(len,hands)),(6,6,6,6,6))
                if len(original)<=4:continue
                prefix=original[:4]
                left=[list(h) for h in hands]
                for _t,moves,_a in prefix:
                    for seat,value in moves:
                        left[seat].remove(value)
                self.assertEqual(tuple(map(len,left)),(2,2,2,2,2))
                for seat in range(5):
                    pair=tuple(sorted(left[seat]))
                    self.assertTrue(prior_play_compatible(anon,pair,prefix,seat),
                                    (mode,seed,seat,pair))
                tables,mass,info=h188_count_five_plan(prefix,mode,5000,2)
                if tables:
                    worlds,before,after,flips=info
                    self.assertTrue(0<=before<=after<=mass and worlds>=1)
                    for seat in range(5):
                        pair=tuple(sorted(left[seat]))
                        self.assertIn(pair,tables[seat])
                new_win,new=play(hands,H188CountFive(mode),
                                 Random(seed+10000000),
                                 trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(hands,new)>10,new_win)
                self.assertEqual(new[:4],prefix)
                if tables:
                    for seat in range(5):
                        pair=tuple(sorted(left[seat]))
                        self.assertEqual(dict(new[4][1])[seat],
                                         tables[seat][pair])

    def test_unsupported_conditions_refused(self):
        with self.assertRaises(ValueError):
            H188CountFive("oracle")
        with self.assertRaises(ValueError):
            H188CountFive("count_rotate_certificate",7000)
        with self.assertRaises(ValueError):
            h188_count_five_plan((),"count_rotate_certificate")
        with self.assertRaises(ValueError):
            h188_count_five_plan((),"random")

    def test_champion_immutable(self):
        seed=1005800888
        hands=deal(5,Random(seed))
        old=play(hands,champion_standard(5),Random(seed+10000000))
        same=play(hands,champion_standard(5),Random(seed+10000000))
        self.assertEqual(old,same)


if __name__=="__main__":
    unittest.main()
