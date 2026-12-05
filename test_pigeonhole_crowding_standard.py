"""Independent skeptical tests for H94 mandatory spare-seat pigeonhole certificate."""
import unittest
from collections import Counter
from random import Random

from game import deal,play
from private_monopoly_certificate_standard import certificate as h92_certificate
from pigeonhole_crowding_standard import (
    crowding_certificate,PigeonholeShield,cohort)
from standard_champions import champion_standard
from final_round_reservation import independent_replay


def hypothetical_public(residual):
    # A physically possible 24-card public multiset, separated into six
    # four-seat rounds for count tests. The artificial before/after markers
    # are NOT claimed to be a reachable strategic transcript.
    shown=Counter({v:3 for v in range(1,11)})
    shown.subtract(Counter(residual))
    assert sum(shown.values())==24 and min(shown.values())>=0
    values=[v for v in range(1,11) for _ in range(shown[v])]
    return tuple((1,tuple((p,values[4*r+p]) for p in range(4)),1)
                 for r in range(6))


class PigeonholeTests(unittest.TestCase):
    def test_strictly_stronger_than_prior_distance_monopoly_obstruction(self):
        # At FOUR's seventh round p has [obsolete 1, final 10].
        # The OTHER 4 remaining cards are three 9s and an obsolete 2.
        # Three OTHER active seats must play, but to count 10 there can be
        # only one 9: two additional non-9 filler cards are needed; just
        # one exists. This does NOT satisfy the original H92 obstruction.
        hand=(1,10)
        h=hypothetical_public([1,10,9,9,9,2])
        self.assertIsNone(h92_certificate(hand,9,h,10,4))
        self.assertEqual(crowding_certificate(hand,9,h,10,4),
                         ((9,),2,1))
        # No two different filler cards physically exist outside p, so a
        # winning single-round play of 9,10 is mathematically impossible.
        opp=(9,9,9,2)
        self.assertLess(sum(v!=9 for v in opp),2)
    def test_filler_boundary_noncertified(self):
        hand=(1,10)
        h=hypothetical_public([1,10,9,9,2,3])
        self.assertIsNone(crowding_certificate(hand,9,h,10,4))
    def test_refuses_duplicate_only_or_nonfinal_or_far(self):
        hand=(1,10)
        h=hypothetical_public([1,10,9,9,9,2])
        self.assertIsNone(crowding_certificate(hand,9,h,9,4))
        self.assertIsNone(crowding_certificate(hand,9,(),10,4))
        self.assertIsNone(crowding_certificate(hand,1,h,10,4))
    def test_actual_source_engine_with_current_champions(self):
        for n in (4,5,6):
            base=champion_standard(n)
            new=PigeonholeShield(n,base)
            for k in range(12):
                seed=534000000+n*10000+k
                hands=deal(n,Random(seed))
                a,old=play(hands,base,Random(seed+10_000_000),trace=True)
                b,current=play(hands,new,Random(seed+10_000_000),trace=True)
                self.assertFalse(a and not b,(n,seed))
                self.assertEqual(independent_replay(hands,old)>10,a)
                self.assertEqual(independent_replay(hands,current)>10,b)
    def test_small_full_reconstruction(self):
        for n in (4,5,6):
            old,new,events=cohort(n,535000000+n*10000,12,audit=12)
            self.assertFalse(any(x and not y for x,y in zip(old,new)))


if __name__=="__main__": unittest.main()
