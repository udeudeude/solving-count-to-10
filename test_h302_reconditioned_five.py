"""H302 independent skeptical checks for policy-conditioned original FIVE posterior."""
import unittest
from collections import Counter
from random import Random

from exact_belief import prior_play_compatible
from game import deal, play
from final_round_reservation import independent_replay
from h295_posterior_repair import H295PosteriorRepair
from h302_reconditioned_five import (
    STARTS, GAMES, CAP, H302ReconditionedFive, h302_five_plan, exact_p,
)


class H302Skeptic(unittest.TestCase):
    def test_frozen_experiment_and_paired_exact(self):
        self.assertEqual((GAMES, CAP), (300, 5000))
        self.assertEqual(STARTS, (2302305000, 2303305000))
        self.assertEqual(exact_p(0, 0), 1.0)
        self.assertEqual(exact_p(3, 0), 0.25)
        self.assertEqual(exact_p(5, 5), 1.0)
        self.assertLess(exact_p(11, 0), 0.01)

    def test_original_one_card_traces_and_exact_actual_policy_support(self):
        seen = 0
        for j in range(22):
            seed = 2300305000 + j
            hands = deal(5, Random(seed))
            self.assertEqual(tuple(map(len, hands)), (6,) * 5)
            self.assertEqual(Counter(v for hand in hands for v in hand),
                             Counter({v: 3 for v in range(1, 11)}))
            old_won, old = play(hands, H295PosteriorRepair(5),
                                Random(seed + 10000000),
                                trace=True, cards_per_turn=1)
            new_won, new = play(hands, H302ReconditionedFive(),
                                Random(seed + 10000000),
                                trace=True, cards_per_turn=1)
            self.assertEqual(old[:4], new[:4], seed)
            self.assertEqual(independent_replay(hands, old) > 10, old_won)
            self.assertEqual(independent_replay(hands, new) > 10, new_won)
            for round_i, (_before, moves, _after) in enumerate(new):
                self.assertEqual(tuple(s for s, _ in moves), tuple(range(5)))
                self.assertEqual(len(moves), 5)
            if len(new) <= 4:
                continue
            seen += 1
            public = new[:4]
            tables, mass, info = h302_five_plan(public)
            if not tables:
                self.assertIn(info[3], ("capped_fallback", "physically_unwinnable"))
                continue
            nworlds, base, best, _tag, _changes = info
            self.assertTrue(0 < base <= mass or base == 0)
            self.assertTrue(base <= best <= mass)
            self.assertTrue(0 < nworlds <= CAP)
            residual = [list(h) for h in hands]
            for _t, moves, _a in public:
                for s, card in moves:
                    residual[s].remove(card)
            for seat, hand in enumerate(residual):
                own_pair = tuple(sorted(hand))
                self.assertEqual(len(own_pair), 2)
                self.assertTrue(prior_play_compatible(
                    H295PosteriorRepair(5), own_pair, public, seat))
                self.assertIn(own_pair, tables[seat])
                self.assertIn(tables[seat][own_pair], own_pair)
        self.assertGreater(seen, 0)

    def test_posterior_depends_only_on_public_history(self):
        # A second reference object's fresh construction cannot change any
        # public Bayesian contingency table for the same public transcript.
        for seed in (2300306001, 2300306002, 2300306003):
            hands = deal(5, Random(seed))
            won, history = play(hands, H295PosteriorRepair(5),
                                 Random(seed + 10000000),
                                 cards_per_turn=1, trace=True)
            if len(history) < 5:
                continue
            public = history[:4]
            first = h302_five_plan(public)
            second = h302_five_plan(tuple(public))
            self.assertEqual(first, second)
            if first[0]:
                self.assertTrue(first[1] > 0)
                self.assertLessEqual(first[2][1], first[2][2])


if __name__ == "__main__":
    unittest.main()
