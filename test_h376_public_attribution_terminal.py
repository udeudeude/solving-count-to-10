"""Independent skeptical source and negative-evidence boundary tests for H376."""
import unittest
from fractions import Fraction
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h375_terminal_ownership_standard import terminal_choice, H375Strategy
from h376_public_attribution_terminal import (
    H376Strategy, owner_for_rank, terminal_choice_h376, MODES,
    CUT, ROUNDS, SIZES,
)
from h150_fanout_prefix_ceiling import opening_only


class H376SkepticTests(unittest.TestCase):
    def test_public_negative_evidence_prior_theorem(self):
        # Before selection, conditioning only on a SPECIFIED rank card
        # occupying one seat's slot, the other two rank cards occupy a
        # uniformly chosen pair among 29 residual slots. This theorem
        # deliberately does NOT condition on behavioral selection.
        for sizes in ((8, 8, 7, 7), (6,)*5, (5,)*6):
            for i, hi in enumerate(sizes):
                self_expected = Fraction(2*(hi-1), 29)
                for j, hj in enumerate(sizes):
                    if i == j:
                        continue
                    other_expected = Fraction(2*hj, 29)
                    self.assertLessEqual(self_expected, other_expected)
                # Probability some remaining rank copy belongs to seen seat.
                numerator = (29 - (hi-1)) * (28 - (hi-1))
                p_same = 1 - Fraction(numerator, 29*28)
                self.assertGreaterEqual(p_same, 0)
                self.assertLessEqual(p_same, 1)

    def test_cyclic_is_exact_h375_implementation(self):
        for n in (4,5,6):
            for seed in range(15):
                physical = deal(n, Random(seed+20375680000))
                baseline = H375Strategy(n, "reference", "owned")
                challenger = H376Strategy(n, "cyclic")
                w1, trace1 = play(physical, baseline,
                                  Random(seed+11), trace=True)
                w2, trace2 = play(physical, challenger,
                                  Random(seed+11), trace=True)
                self.assertEqual((w1, trace1), (w2, trace2))

    def test_history_attribute_controls_nomination(self):
        history = ((1, ((0, 3), (1, 6), (2, 7),
                        (3, 8), (4, 9), (5, 10)), 2),)
        # rank3 cyc owner=(3-1+1)%6=3, not previously seen.
        self.assertEqual(owner_for_rank(6,3,2,history,"cyclic"), 3)
        # 3 was seen by seat0, so favor_seen should reassign it to seat0.
        self.assertEqual(owner_for_rank(6,3,2,history,"favor_seen"), 0)
        # change base to zero for another rank: seen rank6 by seat1, base
        # (6-1+1)%6=0 => avoid_seen remains zero.
        self.assertEqual(owner_for_rank(6,6,2,history,"avoid_seen"), 0)
        self.assertEqual(owner_for_rank(6,6,2,history,"favor_seen"), 1)
        self.assertEqual(owner_for_rank(6,1,2,history,"cover"), 0)
        self.assertEqual(owner_for_rank(6,2,2,history,"cover"), 1)

    def test_invalid_modes_and_no_hidden_hand_arguments(self):
        for args in ((3,"cyclic"),(6,"unknown")):
            with self.assertRaises(ValueError):
                H376Strategy(*args)
        with self.assertRaises(ValueError):
            terminal_choice_h376(4, (), 2, (), 1, "cyclic")
        with self.assertRaises(ValueError):
            owner_for_rank(4, 11, 1, (), "static")
        # Decisions are a pure function of own hand + public data.
        h=((1, ((0,1),(1,2),(2,5),(3,7)), 2),)
        for mode in MODES:
            for n in (4,5,6):
                selection=terminal_choice_h376(n,(2,3,6),2,h,0,mode)
                self.assertIn(selection,(2,3,6))

    def test_original_physical_all_counts(self):
        for n in (4,5,6):
            for seed in (20375690000+n, 20375690003+n):
                physical = deal(n,Random(seed))
                self.assertEqual(tuple(map(len,physical)),SIZES[n])
                for mode in MODES:
                    p=H376Strategy(n,mode)
                    t,prefix,_=opening_only(physical,n,p)
                    win,trace=play(physical,p,Random(seed+10000000),
                                   trace=True,cards_per_turn=1)
                    self.assertEqual(trace[:len(prefix)],prefix)
                    self.assertEqual(independent_replay(physical,trace)>10,win)
                    self.assertLessEqual(len(trace),ROUNDS[n])
                    for _before,moves,_after in trace:
                        self.assertEqual(tuple(seat for seat,_ in moves),
                                         tuple(range(n)))


if __name__ == "__main__":
    unittest.main()
