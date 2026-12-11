"""H479 skeptical original protocol unit, no-forgery and reproducibility checks."""
import unittest
from random import Random
from collections import Counter

from game import deal, play
from h476_independent_endgame_hamming_audit import replay
from h479_private_ten_beacon import (
    H479PrivateTenBeacon, START, decode, exact_paired_two_sided, trial, SEEDS)


class H479BeaconTests(unittest.TestCase):
    def test_certified_orders_and_erasure(self):
        for n in (4,5,6):
            prefix=((1,tuple((j,4) for j in range(n)),1),)*START[n]
            first=(7,tuple((j,3 if j==0 else 8) for j in range(n)),7)
            second=(7,tuple((j,5 if j==0 else 9) for j in range(n)),7)
            self.assertTrue(decode(prefix+(first,second),n))
            self.assertFalse(decode(prefix+(second,first),n))
            self.assertIsNone(decode(prefix+(first,),n))
            self.assertIsNone(decode(prefix+(first,first),n))
            # A card that became obsolete only after the first row is
            # NOT proof that it was available when the signal started.
            big=(7,tuple((j,7 if j==0 else 9) for j in range(n)),7)
            self.assertIsNone(decode(prefix+(first,big),n))

    def test_exact_truthful_both_bits_and_10_response(self):
        n=6
        p=H479PrivateTenBeacon(n,baseline=lambda *args: 9)
        filler=((1,tuple((j,9) for j in range(n)),1),)
        self.assertEqual(p((1,2,10),7,filler,0,Random(1)),1)
        self.assertEqual(p((1,2,9),7,filler,0,Random(1)),2)
        first1=(7,tuple((j,1 if j==0 else 9) for j in range(n)),7)
        first0=(7,tuple((j,2 if j==0 else 9) for j in range(n)),7)
        self.assertEqual(p((2,10),7,filler+(first1,),0,Random(1)),2)
        self.assertEqual(p((1,9),7,filler+(first0,),0,Random(1)),1)
        second1=(7,tuple((j,2 if j==0 else 9) for j in range(n)),7)
        signal1=filler+(first1,second1)
        self.assertTrue(decode(signal1,n))
        self.assertEqual(p((10,4),10,signal1,0,Random(1)),10)
        self.assertEqual(p((10,4),10,signal1,1,Random(1)),4)
        self.assertEqual(p((10,10),10,signal1,1,Random(1)),10)
        self.assertEqual(p((10,4),9,signal1,1,Random(1)),4)

    def test_paired_probability_math(self):
        self.assertEqual(exact_paired_two_sided(0,0),1)
        self.assertEqual(exact_paired_two_sided(1,1),1)
        self.assertEqual(exact_paired_two_sided(5,0),2/32)
        self.assertEqual(exact_paired_two_sided(0,5),2/32)

    def test_original_small_real_games_all_counts(self):
        for n in (4,5,6):
            result=trial(n,SEEDS[n][0],2)
            self.assertEqual(result["games"],2)
            self.assertEqual(len(bytes.fromhex(result["champion_flags_hex"])),2)
            self.assertEqual(len(bytes.fromhex(result["beacon_flags_hex"])),2)
            self.assertEqual(result["counts"]["games"],2)
            self.assertEqual(result["counts"]["champion_wins"],sum(
                bytes.fromhex(result["champion_flags_hex"])))
            self.assertEqual(result["counts"]["beacon_wins"],sum(
                bytes.fromhex(result["beacon_flags_hex"])))


if __name__=="__main__":
    unittest.main()
