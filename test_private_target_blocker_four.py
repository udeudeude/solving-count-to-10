"""Skeptical direct tests for FOUR target-monopoly blocker protection."""
import unittest
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from private_target_blocker_four import PrivateTargetBlockerFour, policies


class FixedFive:
    def __call__(self, hand, target, history, player, rng):
        return 5 if 5 in hand else min(hand)


class TestPrivateTargetBlockerFour(unittest.TestCase):
    def test_unique_monopoly_trigger(self):
        history = ((1, ((0, 2), (1, 5), (2, 5)), 1),)
        shield = PrivateTargetBlockerFour(FixedFive())
        self.assertEqual(shield((2, 2, 5, 7), 2, history, 0, Random(0)), 2)
        self.assertEqual(shield((2, 5, 7), 2, history, 0, Random(0)), 5)

    def test_physical_no_regret_and_sound_absence(self):
        p = policies()
        for seed in range(414400000, 414400160):
            hands = deal(4, Random(seed))
            scores = {}
            for name in ("sound", "target_blocker"):
                win, hist = play(hands, p[name], Random(seed+10_000_000),
                                 trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(hands,hist)>10,win)
                scores[name] = win
                rem = [list(h) for h in hands]
                decoder = (p[name].base.base.base.baseline
                           if name=="target_blocker"
                           else p[name].base.base.baseline)
                for rnd, (_, moves, _) in enumerate(hist):
                    for seat, val in moves:
                        rem[seat].remove(val)
                    absent = decoder.public_absences(hist[:rnd+1])
                    for seat, hand in enumerate(rem):
                        self.assertFalse(set(hand)&absent[seat],
                                         (seed,name,rnd,seat))
            self.assertFalse(scores["sound"] and
                             not scores["target_blocker"])


if __name__=="__main__":
    unittest.main()
