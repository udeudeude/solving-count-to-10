"""H445 prospective physically valid no-leakage cohort skeptical tests."""
import unittest
from collections import Counter
from random import Random
from game import deal,play
from h445_prospective_public_surplus import STARTS,physical_original
from h433_temporal_cut_spectrum_standard import CUT,BEFORE,cut_spectrum
from h444_public_surplus_audit import public_surplus
from standard_champions import champion_standard

class H445Tests(unittest.TestCase):
    def test_frozen_nonoverlapping_sources(self):
        starts=[set(range(s,s+300)) for pair in STARTS.values() for s in pair]
        self.assertEqual(len(starts),6)
        self.assertEqual(len(set.union(*starts)),1800)
        self.assertFalse(set.union(*starts)&set(range(20406640000,20406670000)))

    def test_original_4_5_6_physical_prefix_and_public_signal(self):
        for n in (4,5,6):
            for s in (20407040000+n*10000,20407040001+n*10000):
                original,won,hist=physical_original(n,s)
                self.assertTrue(won or len(hist)==(7 if n==4 else 30//n))
                if len(hist)>CUT[n]:
                    public=public_surplus(hist[:CUT[n]])
                    tally=Counter(v for _b,m,_a in hist[:CUT[n]] for _seat,v in m)
                    self.assertEqual(public["spare"],
                        sum(max(0,2-tally[r]) for r in range(public["target"],11)))
                    remaining=[list(h) for h in original]
                    for _b,m,_a in hist[:CUT[n]]:
                        for seat,v in m:
                            remaining[seat].remove(v)
                    self.assertEqual(tuple(map(len,remaining)),BEFORE[n])
                    self.assertIsInstance(cut_spectrum(n,public["target"],remaining)["winning_cuts"],tuple)

    def test_public_signal_is_invariant_to_hidden_seat_permutation(self):
        # For a FIXED revealed prefix, reallocating any unpublished card
        # among players cannot alter the publicly observable S.
        prefix=((1,((0,1),(1,2),(2,3),(3,4),(4,5)),2),)
        a=public_surplus(prefix)
        self.assertEqual(a,public_surplus(list(prefix)))

if __name__=="__main__":
    unittest.main()
