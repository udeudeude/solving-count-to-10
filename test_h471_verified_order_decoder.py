"""H471 skeptical no-false-positive public decoder + original 30-card witnesses."""
import unittest
from itertools import combinations_with_replacement, permutations
from collections import Counter
from random import Random

from game import deal
from h471_verified_order_decoder import (
    eligible,public_decode,encoded_pair,independent_advance,
    verify_pair_against_others,check_public_transcript)


class VerifiedOrderDecoderTests(unittest.TestCase):
    def test_exhaustive_private_multisets_cannot_fake_public_signature(self):
        # Independent finite exhaustive check: every 0..5 card hand over all
        # original ranks; every possible phase target, all distinct available
        # physical pairs. No added card, hand reveal or erasure misdecoded.
        for count in range(6):
            for hand in combinations_with_replacement(range(1,11),count):
                for target in range(1,11):
                    own=set(v for v in hand if v<target)
                    can=len(own)>=2
                    self.assertEqual(eligible(hand,target),can)
                    for first in set(hand):
                        for second in set(hand):
                            if first==second and Counter(hand)[first]<2:
                                continue
                            decoded=public_decode(target,first,second)
                            if decoded is not None:
                                self.assertTrue(can)
                                self.assertIn(decoded,(0,1))
                                self.assertLess(first,target)
                                self.assertLess(second,target)
                                self.assertNotEqual(first,second)
                    if can:
                        for bit in (0,1):
                            pair=encoded_pair(hand,target,bit)
                            self.assertIsNotNone(pair)
                            self.assertEqual(public_decode(target,*pair),bit)
                            self.assertTrue(all(x in hand for x in pair))
                    else:
                        self.assertIsNone(encoded_pair(hand,target,0))
                        self.assertIsNone(encoded_pair(hand,target,1))

    def test_original_4_5_6_decks_and_adversarial_fixed_other_rows(self):
        seen=Counter()
        for players in (4,5,6):
            for seed in range(120):
                hands=deal(players,Random(seed+471000*players))
                self.assertEqual(Counter(v for h in hands for v in h),
                                 Counter({r:3 for r in range(1,11)}))
                self.assertEqual(tuple(map(len,hands)),
                                 (8,8,7,7) if players==4 else (30//players,)*players)
                for target in range(2,11):
                    for seat,h in enumerate(hands):
                        if not eligible(h,target):continue
                        others=[sorted(cards) for s,cards in enumerate(hands) if s!=seat]
                        firsts=[v[0] for v in others]
                        seconds=[v[1] for v in others]
                        for bit in (0,1):
                            first,second=encoded_pair(h,target,bit)
                            at1,at2=verify_pair_against_others(
                                target,first,second,firsts,seconds)
                            self.assertEqual(public_decode(target,first,second),bit)
                            row1=tuple((s,first if s==seat else min(hands[s]))
                                       for s in range(players))
                            row2=tuple((s,second if s==seat else sorted(hands[s])[1])
                                       for s in range(players))
                            history=((target,row1,at1),(at1,row2,at2))
                            self.assertEqual(check_public_transcript(
                                target,history,seat,0),bit)
                            seen[players]+=1
        self.assertTrue(all(seen[n]>200 for n in (4,5,6)))

    def test_no_decoding_from_incomplete_public_sequence(self):
        history=((4,((0,2),(1,4),(2,7),(3,8)),5),)
        self.assertIsNone(check_public_transcript(4,history,0,0))
        self.assertIsNone(public_decode(4,2,2))
        self.assertIsNone(public_decode(4,2,4))


if __name__=="__main__":
    unittest.main()
