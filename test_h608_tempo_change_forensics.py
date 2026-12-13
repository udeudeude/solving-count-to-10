"""Independent adversarial arithmetic and full-physical H608 audit tests."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from standard_champions import champion_standard
from h607_singleton_tempo import CAP
from h608_tempo_change_forensics import advance, tail_forced, audit


def two_row_outcome(target,hands,first):
    remain=[list(h) for h in hands]
    for seat,v in enumerate(first):
        remain[seat].remove(v)
    mid=advance(target,first)
    if mid>10:
        return True
    return advance(mid,[h[0] for h in remain])>10


class H608SkepticalTests(unittest.TestCase):
    def test_singleton_count_and_collision_are_independent(self):
        self.assertEqual(advance(8,(9,1,2,3,5)),8)
        self.assertEqual(advance(8,(8,1,2,3,5)),9)
        self.assertEqual(advance(8,(8,9,10,3,5)),11)
        self.assertEqual(advance(8,(8,9,9,3,5)),9)

    def test_prior_H509_obsolete_exchange_witness_not_rediscovered(self):
        # Original, genuinely 5-player residual from the earlier H509 proof.
        h=((1,8),(2,9),(3,10),(4,5),(6,7))
        self.assertFalse(two_row_outcome(8,h,(1,9,10,4,6)))
        self.assertTrue(two_row_outcome(8,h,(8,9,10,4,6)))

    def test_prior_H507_future_exchange_counterexample(self):
        # Original earlier theorem's residual, not a new H608 witness.
        h=((8,9),(1,9),(2,10),(3,4),(5,6))
        self.assertTrue(two_row_outcome(8,h,(9,1,2,3,5)))
        self.assertFalse(two_row_outcome(8,h,(8,1,2,3,5)))

    def test_original_five_six_forced_suffix_replay_is_independent(self):
        for players in (5,6):
            for seed in (20608880000+players,20608890000+players):
                hands=deal(players,Random(seed))
                win,trace=play(hands,champion_standard(players),
                        Random(seed+10_000_000),trace=True,cards_per_turn=1)
                self.assertEqual(Counter(v for h in hands for v in h),
                                 Counter({v:3 for v in range(1,11)}))
                if len(trace)>=CAP[players]-1:
                    original=trace[:CAP[players]-2]
                    row=[v for _,v in trace[CAP[players]-2][1]]
                    offline=tail_forced(hands,original,row)
                    self.assertEqual(offline[0],win)
                    self.assertEqual(offline[1],trace[CAP[players]-2][2])

    def test_four_archived_deal_classification_checks_original_flags(self):
        out=audit(4)
        self.assertEqual(out["original_complete_games_checked"],360)
        self.assertEqual(out["category_outcome"]["spend"].get("interventions",0),0)
        self.assertEqual(out["category_outcome"]["reserve"]["interventions"],15)
        self.assertEqual(len(out["records"]),15)


if __name__=="__main__":
    unittest.main()
