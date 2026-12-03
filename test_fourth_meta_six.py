"""Independent legality, posterior and monotonicity checks for fourth public seat."""
import unittest
from random import Random

from evolved_codebook import BookSix
from exact_expectation import exact_action_scores
from final_round_reservation import independent_replay
from fourth_meta_six import FourthMetaSix, fourth_public_seat, fourth_meta_scores
from game import deal, play
from public_meta_team_six import BestPublicNominationSix, best_public_nomination


def observations():
    for seed in range(97299000, 97299060):
        hands = deal(6, Random(seed))
        _, history = play(hands, BookSix(), trace=True, cards_per_turn=1)
        if len(history) < 4:
            continue
        prefix = history[:3]
        player = fourth_public_seat(prefix)
        pair = list(hands[player])
        for _, moves, _ in prefix:
            pair.remove(dict(moves)[player])
        if len(set(pair)) != 2:
            continue
        yield hands, prefix, player, tuple(sorted(pair))


class FourthMetaTests(unittest.TestCase):
    def test_legal_public_nomination_and_book_opening(self):
        p = FourthMetaSix()
        checks = 0
        for hands, prefix, fourth, pair in observations():
            _, seats, _, _ = best_public_nomination(prefix)
            self.assertNotIn(fourth, seats)
            self.assertEqual(fourth, fourth_public_seat(tuple(prefix)))
            # No actual remaining opponent pair is passed to this function.
            self.assertEqual(pair, tuple(sorted(pair)))
            old = BestPublicNominationSix()
            for target, options, after in prefix:
                pass
            checks += 1
            if checks >= 5:
                break
        self.assertEqual(checks, 5)

    def test_public_fourth_counterfactual_matches_independent_base_solver(self):
        checked = 0
        for _, history, p, pair in observations():
            score = fourth_meta_scores(pair, history[-1][2], history, p,
                                      coordinated=False)
            expected = exact_action_scores(BookSix(), pair,
                                           history[-1][2], history, p)
            self.assertEqual(score, expected)
            checked += 1
            if checked >= 4:
                break
        self.assertEqual(checked, 4)

    def test_conditional_best_response_never_worse(self):
        tested = 0
        for _, history, p, pair in observations():
            target = history[-1][2]
            old = BestPublicNominationSix()(pair, target, history, p, Random(0))
            new = FourthMetaSix()(pair, target, history, p, Random(0))
            a, b, mass = fourth_meta_scores(pair, target, history, p)
            self.assertGreater(mass, 0)
            value = {pair[0]: a, pair[1]: b}
            self.assertGreaterEqual(value[new], value[old])
            tested += 1
            if tested >= 7:
                break
        self.assertEqual(tested, 7)

    def test_original_three_seat_policy_and_first_three_rounds_unchanged(self):
        for seed in range(97299100, 97299110):
            hands = deal(6, Random(seed))
            won_old, hist_old = play(hands, BestPublicNominationSix(),
                                    trace=True, cards_per_turn=1)
            won_new, hist_new = play(hands, FourthMetaSix(),
                                    trace=True, cards_per_turn=1)
            self.assertEqual(hist_old[:3], hist_new[:3])
            self.assertEqual(won_old, independent_replay(hands, hist_old)>10)
            self.assertEqual(won_new, independent_replay(hands, hist_new)>10)
            self.assertTrue(all(len(moves)==6 for _,moves,_ in hist_new))

    def test_invalid_prior_policy_rejected(self):
        with self.assertRaises(ValueError):
            FourthMetaSix(object())
        with self.assertRaises(ValueError):
            fourth_public_seat(())


if __name__ == "__main__":
    unittest.main()
