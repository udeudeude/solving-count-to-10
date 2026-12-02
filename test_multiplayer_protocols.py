"""Checks for new 4-, 5-, and 6-player one-card protocols."""
from collections import Counter
from random import Random
import unittest

from game import deal, play, lowest
from search_multiplayer_protocols import Protocol, cohort, paired
from multiplayer_results import coordinated, NUMBER_OF_PLAYERS

class OneCardProtocolTests(unittest.TestCase):
    def test_one_card_from_every_nonempty_hand(self):
        for players in (4, 5, 6):
            for seed in range(24):
                _,history = play(deal(players, Random(seed)), lowest, trace=True)
                for _, moves, _ in history:
                    self.assertEqual(len(moves), len(set(p for p,_ in moves)))
                    self.assertLessEqual(len(moves), players)

    def test_protocols_are_legal_with_unequal_hands(self):
        for players in (4, 5, 6):
            for mode in ("standard", "dump", "soft_dump", "frontier", "reverse"):
                p=Protocol(players, "time", 3, mode, True, True)
                for seed in range(15):
                    _,history=play(deal(players,Random(seed)),p,trace=True)
                    self.assertTrue(all(len(moves)<=players for _, moves, _ in history))

    def test_monopoly_certificate_uses_only_public_and_private_cards(self):
        public=((1, ((1,5),(3,8)),1),)
        # Two local copies plus one publicly discarded copy certify value 5.
        p=Protocol(6, "time", 3, "standard")
        self.assertEqual(p((4,5,5,6),4,public,0,Random(1)),5)
        self.assertEqual(p((4,5,5,6),4,public,0,Random(999)),5)
        self.assertEqual(p((4,5,6),4,public,0,Random(1)),6)

    def test_paired_interval_exact_identity(self):
        a=bytearray([1,0,1,0,1,0])
        rescued,lost,d,half=paired(a,a)
        self.assertEqual((rescued,lost,d,half),(0,0,0.0,0.0))
        rescued,lost,d,half=paired(bytearray([1,1,0,0]),
                                    bytearray([0,1,1,0]))
        self.assertEqual((rescued,lost,d),(1,1,0.0))
        self.assertGreater(half,0)

    def test_benchmark_is_reproducible_and_replayable(self):
        for players in (4,5,6):
            NUMBER_OF_PLAYERS[0]=players
            policies={"lowest":lowest,
                      "old":coordinated(horizon=1 if players==4 else 3,
                                        certificate_first=True),
                      "new":Protocol(players, "stall", 3, "soft_dump")}
            a=cohort(players, 38000000, 30, policies, audit=True)
            b=cohort(players, 38000000, 30, policies, audit=False)
            self.assertEqual(a,b)
            self.assertEqual(len(a["new"]),30)

if __name__ == "__main__":
    unittest.main()
