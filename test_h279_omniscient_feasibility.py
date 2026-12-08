"""Independent H279 skeptical checks; don't classify failed search as impossibility."""
from collections import Counter
from random import Random
import unittest

from game import deal
from standard_champions import champion_standard
from h279_omniscient_feasibility import (
    STARTS, N, score, find_certificate, validate_certificate,
    RetrospectiveSchedule,
)


class H279IndependentSkeptics(unittest.TestCase):
    def test_all_primary_original_hands_and_unequal_four(self):
        expected={4:(8,8,7,7),5:(6,)*5,6:(5,)*6}
        for players in (4,5,6):
            for seed in (0,1,2):
                physical=deal(players,Random(players*10000+seed))
                self.assertEqual(tuple(map(len,physical)),expected[players])
                self.assertEqual(Counter(v for h in physical for v in h),
                                 Counter({v:3 for v in range(1,11)}))
                schedule=tuple(tuple(sorted(h)) for h in physical)
                won,trace=validate_certificate(physical,schedule)
                self.assertEqual(won,score(schedule)[0]==10)
                self.assertTrue(trace)

    def test_deterministic_own_hand_permutation_and_physical_replay(self):
        for players in (4,5,6):
            hands=deal(players,Random(1899000000+players))
            found,progress=find_certificate(hands,2199000000+players,2,20)
            again,progress2=find_certificate(hands,2199000000+players,2,20)
            self.assertEqual((found,progress),(again,progress2))
            self.assertTrue(0<=progress<=10)
            for hand,ordering in zip(hands,found):
                self.assertEqual(Counter(hand),Counter(ordering))
            won,_=validate_certificate(hands,found)
            self.assertEqual(won,progress==10)

    def test_bad_certificate_detected(self):
        hands=deal(6,Random(1799000001))
        wrong=[tuple(h) for h in hands]
        wrong[0]=(11,)+wrong[0][1:]
        with self.assertRaises(AssertionError):
            validate_certificate(hands,tuple(wrong))

    def test_frozen_seed_blocks_and_separate_live_registry(self):
        blocks=[set(range(start,start+N))
                for players in (4,5,6) for start in STARTS[players]]
        for i,one in enumerate(blocks):
            self.assertTrue(all(one.isdisjoint(other) for other in blocks[i+1:]))
        for players in (4,5,6):
            self.assertNotIsInstance(champion_standard(players),RetrospectiveSchedule)


if __name__=="__main__":
    unittest.main()
