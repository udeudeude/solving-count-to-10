"""Independent checks of the exact but unplayable matching certificate."""
from random import Random
import unittest

from game import deal, play
from final_round_reservation import champion, ReserveFinalOwner, omniscient_two_round_possible
from endgame_matching import matching_certificate, certificate_replay
from multiplayer_results import NUMBER_OF_PLAYERS


class MatchingTests(unittest.TestCase):
    def test_certificate_constructs_a_win(self):
        hands = [(5,1),(6,1),(7,1),(8,1),(9,1),(10,1)]
        bits = matching_certificate(hands, 5)
        self.assertIsNotNone(bits)
        self.assertEqual(certificate_replay(hands, 5, bits)[1], 11)

    def test_certificate_not_necessary(self):
        # Player five alone can supply 9 or 10, not both in the final
        # round. But fourth-round progress through 9 makes 9 unnecessary.
        hands = [(5,1),(5,1),(6,6),(7,7),(8,8),(9,10)]
        self.assertIsNone(matching_certificate(hands, 5))
        self.assertTrue(omniscient_two_round_possible(hands, 5))

    def test_impossible_six_number_match(self):
        hands = [(5,6)] * 6
        self.assertIsNone(matching_certificate(hands, 5))

    def test_all_found_certificates_are_sound(self):
        NUMBER_OF_PLAYERS[0] = 6
        base = ReserveFinalOwner(6, champion(6))
        found = 0
        for seed in range(150):
            hands = deal(6, Random(75000000+seed))
            _, history = play(hands, base, trace=True)
            if len(history) <= 3:
                continue
            residual = [list(h) for h in hands]
            for _, actions, _ in history[:3]:
                for p, v in actions:
                    residual[p].remove(v)
            target = history[2][2]
            bits = matching_certificate(residual, target)
            if bits is not None:
                found += 1
                fourth, fifth = certificate_replay(residual,target,bits)
                self.assertGreaterEqual(fourth,target)
                self.assertEqual(fifth,11)
                self.assertTrue(omniscient_two_round_possible(residual,target))
        self.assertGreater(found,0)


if __name__ == "__main__":
    unittest.main()
