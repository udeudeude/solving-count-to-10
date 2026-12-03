"""Independent tests of public fourth-seat alternative nominations."""
import unittest
from collections import Counter
from random import Random

from evolved_codebook import BookSix
from final_round_reservation import independent_replay
from fourth_meta_six import FourthMetaSix, fourth_meta_scores, fourth_public_seat
from fourth_role_six import FourthRoleSix, MODES, public_nominee
from game import deal, play
from public_meta_team_six import BestPublicNominationSix, best_public_nomination


class FourthRoleTests(unittest.TestCase):
    def test_nominations_public_and_exclude_team(self):
        observed = {mode: set() for mode in MODES}
        for seed in range(97899000, 97899028):
            hands = deal(6, Random(seed))
            _, hist = play(hands, BookSix(), trace=True, cards_per_turn=1)
            if len(hist) < 4:
                continue
            prefix = hist[:3]
            _, seats, _, _ = best_public_nomination(prefix)
            for mode in MODES:
                p = public_nominee(prefix, mode)
                self.assertNotIn(p, seats)
                self.assertEqual(p, public_nominee(tuple(prefix), mode))
                observed[mode].add(p)
            self.assertEqual(public_nominee(prefix, "clock"),
                             fourth_public_seat(prefix))
        self.assertTrue(all(observed.values()))
        with self.assertRaises(ValueError):
            public_nominee((), "quiet")
        with self.assertRaises(ValueError):
            FourthRoleSix("not-a-mode")

    def test_legacy_clock_rewrite_is_exactly_identical(self):
        for seed in range(97899100, 97899110):
            hands = deal(6, Random(seed))
            old, hist_old = play(hands, FourthMetaSix(),
                                 trace=True, cards_per_turn=1)
            new, hist_new = play(hands, FourthRoleSix("clock"),
                                 trace=True, cards_per_turn=1)
            self.assertEqual((new, hist_new), (old, hist_old))
            self.assertEqual((independent_replay(hands, hist_new)>10), new)

    def test_conditional_best_response_and_early_round_parity(self):
        checked = 0
        for seed in range(97899200, 97899248):
            hands = deal(6, Random(seed))
            _, hist = play(hands, BookSix(), trace=True, cards_per_turn=1)
            if len(hist) < 4:
                continue
            prefix = hist[:3]
            target = prefix[-1][2]
            for mode in ("productive", "quiet", "collision"):
                seat = public_nominee(prefix, mode)
                own = list(hands[seat])
                for _, moves, _ in prefix:
                    own.remove(dict(moves)[seat])
                if len(set(own)) != 2:
                    continue
                pair = tuple(sorted(own))
                old = BestPublicNominationSix()(pair, target,
                                                prefix, seat, Random(0))
                new = FourthRoleSix(mode)(pair, target,
                                          prefix, seat, Random(0))
                if any(Counter(v for _, moves, _ in prefix
                               for _, v in moves)[v] == 3
                       for v in range(target, 11)):
                    self.assertEqual(new, old)
                    continue
                a, b, mass = fourth_meta_scores(pair, target, prefix, seat,
                                                  nominated_seat=seat)
                self.assertGreater(mass, 0)
                values = {pair[0]: a, pair[1]: b}
                self.assertGreaterEqual(values[new], values[old])
                checked += 1
                if checked >= 12:
                    break
            if checked >= 12:
                break
        self.assertEqual(checked, 12)

    def test_non_team_only_and_one_card_games(self):
        for seed in range(97899300, 97899308):
            hands = deal(6, Random(seed))
            baseline, hist0 = play(hands, BestPublicNominationSix(),
                                   trace=True, cards_per_turn=1)
            for mode in MODES:
                won, hist = play(hands, FourthRoleSix(mode),
                                 trace=True, cards_per_turn=1)
                self.assertEqual(hist[:3], hist0[:3])
                self.assertEqual((independent_replay(hands, hist)>10), won)
                self.assertTrue(all(len(moves) == 6 for _, moves, _ in hist))


if __name__ == "__main__":
    unittest.main()
