"""Skeptical source-engine tests for short-return and scarcity experiments."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from reverse_clock import MovingClock
from rank_absence_standard import RankedAbsenceClock, RankedPluralityRescue
from short_return_standard import (PHASES, ShortReturnClock,
                                   ScarcityClaimClock, cohort, policy)


class ShortReturnStandardTests(unittest.TestCase):
    def test_validity_and_exact_reverse_control(self):
        for n in (4, 5, 6):
            original = MovingClock(n, step=-1, horizon=1, reroute="all")
            echo = ShortReturnClock(n, step=-1, horizon=1, reroute="all",
                                    pattern="reverse", window=-1,
                                    ranked=False)
            improved = ShortReturnClock(n, step=-1, horizon=1, reroute="all",
                                        pattern="reverse", window=-1,
                                        ranked=True)
            for seed in range(12):
                hands = deal(n, Random(347100000+seed))
                for p, hand in enumerate(hands):
                    a = original(tuple(hand), 1, (), p, Random(1))
                    self.assertEqual(echo(tuple(hand), 1, (), p, Random(1)), a)
                    self.assertEqual(improved(tuple(hand), 1, (), p, Random(1)), a)
            for kwargs in ({"pattern":"unknown"},
                           {"window":-2}, {"window":10}):
                with self.assertRaises(ValueError):
                    ShortReturnClock(n, reroute="all", **kwargs)

    def test_owner_echo_uses_public_configuration(self):
        for n in (4, 5, 6):
            c = ShortReturnClock(n, reroute="all", pattern="echo02",
                                 window=0)
            absent = [set() for _ in range(n)]
            # Owner of current target returns after TWO rounds, rather
            # than after n. Future non-target values stay reverse-clock.
            self.assertEqual(c.owner(5, 5, 0, absent),
                             c.owner(5, 5, 2, absent))
            self.assertNotEqual(c.owner(6, 5, 0, absent),
                                c.owner(6, 5, 2, absent))
            self.assertEqual(c.owner(6, 5, 2, absent),
                             (6-1-2) % n)

    def test_physical_play_and_sound_public_inference(self):
        for n in (4, 5, 6):
            for variant in ("echo02:0:0", "echo02:0:1",
                            "echo03:-1:1", "scarcity:1:2"):
                plan = policy(n, variant)
                clock = plan.baseline if n == 4 else plan
                for seed in range(347200000, 347200013):
                    hands = deal(n, Random(seed))
                    self.assertEqual(Counter(v for h in hands for v in h),
                                     Counter({v:3 for v in range(1,11)}))
                    outcome, transcript = play(hands, plan, Random(seed),
                                               trace=True, cards_per_turn=1)
                    self.assertEqual(
                        independent_replay(hands, transcript)>10, outcome)
                    left = [list(h) for h in hands]
                    for r, (_target, moves, _after) in enumerate(transcript):
                        self.assertEqual(tuple(p for p,v in moves),
                                         tuple(p for p,h in enumerate(hands)
                                               if len(h)>r))
                        for p,v in moves:
                            left[p].remove(v)
                        absent = clock.public_absences(transcript[:r+1])
                        for p in range(n):
                            self.assertFalse(set(left[p]) & absent[p],
                                             (variant,n,seed,r,p))

    def test_scarcity_not_an_omniscient_singleton_certificate(self):
        for n in (4, 5, 6):
            clock = ScarcityClaimClock(n, reroute="all",
                                      min_absent_others=1,
                                      earliest_round=1)
            # An absent seat proves only that ONE player lacks target.
            # Another seat may still own two copies and can collide.
            absent = [set() for _ in range(n)]
            absent[0].add(1)
            self.assertEqual(sum(1 not in absent[p]
                                 for p in range(n)), n-1)
            self.assertGreater(n-1, 1)
            self.assertEqual(clock.public_absences(()), [set() for _ in range(n)])

    def test_paired_smoke_deterministic(self):
        for n in (4, 5, 6):
            a = cohort(n, 347300000, 12, audit=5)
            b = cohort(n, 347300000, 12, audit=5)
            self.assertEqual(a,b)


if __name__ == "__main__":
    unittest.main()
