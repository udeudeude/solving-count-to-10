"""H537 skeptical STANDARD physical and private-boundary tests."""
import unittest
from collections import Counter
from random import Random
from game import deal,play
from h537_cascade_window import (STARTS,MODES,H537Window,
    hypothetical_opponents,expected_window,independent_replay,
    progress,trial,sizes)

class H537Tests(unittest.TestCase):
    def test_real_full_games_all_standard_counts(self):
        for n in (4,5,6):
            original=deal(n,Random(370000+n))
            self.assertEqual(tuple(map(len,original)),sizes(n))
            for mode in MODES:
                won,hist=play(original,H537Window(n,mode),
                              Random(90000+n),trace=True)
                recovered,death=independent_replay(original,hist,n)
                self.assertEqual(won,recovered)
                self.assertTrue(death is None or death>=1)
                self.assertTrue(won or len(hist)==(7 if n==4 else 30//n))
    def test_sampler_uses_own_public_cards_only(self):
        for n in (4,5,6):
            original=deal(n,Random(66000+n))
            first=tuple((s,hand[0]) for s,hand in enumerate(original))
            current=progress(1,first)
            history=((1,first,current),)
            for seat in range(n):
                own=list(original[seat])
                own.remove(first[seat][1])
                for sample in hypothetical_opponents(
                        tuple(own),current,history,seat,n,8):
                    self.assertEqual(tuple(s for s,_v in sample),
                        tuple(s for s in range(n) if s!=seat))
                    self.assertEqual(len(sample),n-1)
                    self.assertTrue(all(1<=v<=10 for _s,v in sample))
                outside=Counter({v:3 for v in range(1,11)})
                outside.subtract(Counter(v for _s,v in first))
                outside.subtract(Counter(own))
                self.assertEqual(sum(outside.values()),sum(sizes(n))-n-len(own))
    def test_private_window_and_rejection(self):
        n=6
        original=deal(n,Random(1000))
        first=tuple((s,h[0]) for s,h in enumerate(original))
        history=((1,first,progress(1,first)),)
        own=list(original[0])
        own.remove(first[0][1])
        options=sorted(set(own))[:3]
        values=expected_window(tuple(own),history[0][2],history,0,n,
                               options,"insurance",8)
        self.assertEqual(set(values),set(options))
        self.assertTrue(all(isinstance(x,float) for x in values.values()))
        with self.assertRaises(ValueError):
            list(hypothetical_opponents((1,)*5,2,history,0,n))
    def test_two_seed_frozen_sample_and_first_round_identity(self):
        for n in (4,5,6):
            result=trial(n,STARTS[n][0],2)
            self.assertTrue(result["full_game"])
            self.assertTrue(result["first_row_identical"])
            self.assertFalse(result["holdouts_used"])
            for mode in MODES:
                for metric in result["flags_hex"][mode]:
                    self.assertEqual(len(result["flags_hex"][mode][metric]),4)
    def test_bad_input_and_counterexample_physics(self):
        for n in (3,7):
            with self.assertRaises(ValueError):
                H537Window(n,"champion")
        with self.assertRaises(ValueError):
            H537Window(4,"invented")
        with self.assertRaises(ValueError):
            trial(4,1234,2)
        self.assertEqual(progress(3,((0,3),(1,4),(2,5),(3,5))),5)

if __name__=="__main__":
    unittest.main()
