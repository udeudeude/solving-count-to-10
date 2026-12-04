"""Skeptical prefetch-aware inverse-choice inference tests."""
import unittest
from collections import Counter
from random import Random

from game import deal,play
from prefetch_aware_standard import PrefetchAwareRankedClock,candidate,reference,cohort
from final_round_reservation import independent_replay


class PrefetchAwareTests(unittest.TestCase):
    def test_public_exception_does_not_infer_false_rank_absence(self):
        clock=PrefetchAwareRankedClock(4,step=-1,horizon=1,reroute="all")
        original=reference(4).baseline
        # At round zero two 2s are publicly sacrificed. At round one
        # seat 2 prefetches the sole remaining 2. An unowned 2 would
        # ordinarily prove that seat 2 lacks its assigned future 4,8.
        hist=(
            (1,((0,2),(1,2),(2,3),(3,4)),1),
            (1,((0,5),(1,6),(2,2),(3,7)),1),
        )
        aware=clock.public_absences(hist)
        naive=original.public_absences(hist)
        self.assertNotIn(8,aware[2])
        self.assertIn(8,naive[2])

    def test_unaffected_rank_inference_survives(self):
        clock=PrefetchAwareRankedClock(4,step=-1,horizon=1,reroute="all")
        # In round 0 no copies have been revealed; a high 9 implies
        # that owned lower 1 and 5 were not held.
        self.assertTrue({1,5}.issubset(clock.public_absences(
            ((1,((0,9),),1),))[0]))

    def test_full_physical_auditor_all_variants(self):
        for n in (4,5,6):
            policy=candidate(n)
            for seed in range(355400000,355400150):
                hands=deal(n,Random(seed))
                won,hist=play(hands,policy,trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(hands,hist)>10,won)
                remaining=[list(h) for h in hands]
                for r,(_before,moves,_after) in enumerate(hist):
                    self.assertEqual([s for s,_ in moves],
                                     [s for s,h in enumerate(remaining) if h])
                    for s,value in moves:
                        remaining[s].remove(value)
                    if n==4:
                        known=policy.base.baseline.public_absences(hist[:r+1])
                        for seat,hand in enumerate(remaining):
                            self.assertFalse(set(hand)&known[seat],
                                (n,seed,r,seat,hand,known[seat]))

    def test_advanced_openings_preserved(self):
        for n in (5,6):
            for seed in range(355600000,355600004):
                hands=deal(n,Random(seed))
                _,old=play(hands,reference(n,True),trace=True,cards_per_turn=1)
                _,new=play(hands,candidate(n,True),trace=True,cards_per_turn=1)
                self.assertEqual(old[:4 if n==5 else 3],
                                 new[:4 if n==5 else 3])

    def test_reproducible(self):
        self.assertEqual(cohort(4,355800000,25,audit=12),
                         cohort(4,355800000,25,audit=12))


if __name__=="__main__":
    unittest.main()
