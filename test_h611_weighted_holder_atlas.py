"""Independent H611 exact mathematics, physical engine and leakage skepticism."""
import unittest
from collections import Counter
from itertools import combinations
from random import Random
from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h611_weighted_holder_atlas import (
    CAP, STARTS, weighted_cut, physical_baseline, public_source,
    classify, masks_from_train, LearnedTurnstile, study, paired,
)


class H611Skeptics(unittest.TestCase):
    def test_weighted_cut_against_independently_computed_scores(self):
        r = Random(111)
        for n in (4, 5, 6):
            for _ in range(100):
                weights = {e: r.randrange(9) for e in combinations(range(n), 2)}
                mask, value = weighted_cut(n, weights)
                independently = [
                    sum(w for (a, b), w in weights.items()
                        if ((m >> a) & 1) ^ ((m >> b) & 1))
                    for m in range(1 << n)]
                self.assertEqual(value, max(independently))
                self.assertEqual(independently[mask], value)
        with self.assertRaises(ValueError):
            weighted_cut(3, {})
        with self.assertRaises(ValueError):
            weighted_cut(5, {(0, 1): -1})

    def test_original_thirty_card_exact_slot_placement(self):
        self.assertEqual(physical_baseline(4, 0)["one_shot_success"], 301)
        self.assertEqual(physical_baseline(4, 2)["one_shot_success"], 302)
        self.assertEqual(physical_baseline(5, 0)["one_shot_success"], 274)
        self.assertEqual(physical_baseline(6, 0)["one_shot_success"], 266)
        for n in (4, 5, 6):
            for seat in range(n):
                x = physical_baseline(n, seat)
                self.assertEqual(sum(x["slots"]), 29)
                self.assertEqual(x["denominator"], 406)
                self.assertEqual(x["private_double_success"],
                                 sum(v * (v - 1) // 2 for v in x["slots"]))
                self.assertLessEqual(x["one_shot_success"], 406)

    def test_original_one_card_history_and_private_gate(self):
        for n in (4, 5, 6):
            seed = STARTS[n][0]
            hands = deal(n, Random(seed))
            self.assertEqual(Counter(v for h in hands for v in h),
                             Counter({v: 3 for v in range(1, 11)}))
            won, trace = play(hands, champion_standard(n),
                              Random(seed + 10000000), trace=True)
            self.assertEqual(independent_replay(hands, trace) > 10, won)
            self.assertLessEqual(len(trace), CAP[n])
            state, event = classify(n, hands, trace, seed)
            self.assertIn(state, {"early_end", "other_public_multiplicity",
                                  "private_double", "split"})
            self.assertEqual(event is not None, state == "split")
        h = ((1, ((0, 8), (1, 7), (2, 9)), 1),)
        self.assertEqual(public_source(h, 7), 1)
        self.assertIsNone(public_source(h, 2))

    def test_masks_use_training_only_and_private_duplicate_certificate(self):
        n = 5
        train = [(0, 1, 3, 7, 11), (0, 1, 3, 7, 12), (2, 0, 4, 7, 13)]
        g, by = masks_from_train(n, train)
        self.assertEqual(len(by), n)
        self.assertTrue(all(0 <= x < 1 << n for x in by))
        model = LearnedTurnstile(n, tuple([0] * n))
        # Artificial public tuples lack the champion's fourth-round flag;
        # replace ONLY the unrelated champion proposal in this gate unit.
        model.base = lambda hand, target, history, seat, rng: target
        history = tuple((1, tuple((s, 7 if s == 0 and t == 0 else 10)
                                  for s in range(n)), 1)
                        for t in range(CAP[n] - 2))
        self.assertEqual(model((7, 7, 10), 7, history, 1, Random(9)), 7)
        self.assertEqual(model((7, 2), 7, history, 1, Random(9)), 2)
        with self.assertRaises(ValueError):
            LearnedTurnstile(4, (0, 0, 0, 0))

    def test_independent_play_policy_and_prefix(self):
        for n in (5, 6):
            seed = STARTS[n][1]
            original = deal(n, Random(seed))
            change = play(original, LearnedTurnstile(n, tuple([0] * n)),
                          Random(seed + 10000000), trace=True)
            base = play(original, champion_standard(n),
                        Random(seed + 10000000), trace=True)
            self.assertEqual(independent_replay(original, change[1]) > 10,
                             change[0])
            self.assertEqual(base[1][:CAP[n] - 2], change[1][:CAP[n] - 2])

    def test_bounded_registered_smoke_and_paired_math(self):
        self.assertEqual(paired([0] * 10, [1] * 10)["exact_p"], 0.001953125)
        for n in (4, 5, 6):
            x = study(n, 2)
            self.assertEqual(x["games_per_block"], 2)
            self.assertEqual(sum(x["train_status"].values()), 2)
            self.assertEqual(sum(x["test_status"].values()), 2)
            self.assertEqual(x["original_full_game_test"] is None, n == 4)


if __name__ == "__main__":
    unittest.main()
