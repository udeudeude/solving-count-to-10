"""Independent skeptical tests for the retrospective H304 death clock."""
import unittest
from collections import Counter
from random import Random

from game import deal, play, lowest, lowest_useful
from h303_terminal_oracle_gap import CUT, audit_game
from h304_extinction_clock import first_extinction, pair_p


def adversarial_public_last(hand, target, history, seat, rng):
    # Six seats have (1,3,5,7,9) for seats 0,1,2 and (2,4,6,8,10)
    # for 3,4,5. Two 2s are wasted in round one; the last 2 is played
    # too early in round two while target 1 still remains.
    if not history:
        return {0: 1, 1: 1, 2: 3, 3: 2, 4: 2, 5: 4}[seat]
    if len(history) == 1 and seat == 5:
        return 2
    return min((v for v in hand if v not in (1, 2)), default=min(hand))


class H304SkepticalTests(unittest.TestCase):
    def test_exact_public_three_way_collision_early(self):
        deck = [v for v in range(1, 11) for _ in range(3)]
        hands = [deck[i::6] for i in range(6)]
        def triple_one(hand, target, history, seat, rng):
            if not history and seat in (0, 1, 2):
                return 1
            return min(hand)
        won, trace = play(hands, triple_one, Random(8), trace=True)
        self.assertFalse(won)
        first = first_extinction(hands, trace)[0]
        self.assertEqual((first["round"], first["rank"],
                          first["type"], first["copies_played_this_round"]),
                         (1, 1, "three_at_once", 3))
        self.assertFalse(first["holder_had_alternative"])

    def test_publicly_known_last_copy_burn_with_an_alternative(self):
        deck = [v for v in range(1, 11) for _ in range(3)]
        hands = [deck[i::6] for i in range(6)]
        won, trace = play(hands, adversarial_public_last, Random(9),
                          trace=True, cards_per_turn=1)
        self.assertFalse(won)
        self.assertEqual(trace[0][2], 1)
        self.assertEqual(trace[1][0], 1)
        first = first_extinction(hands, trace)[0]
        self.assertEqual((first["round"], first["rank"],
                          first["type"], first["prior_public_copies"]),
                         (2, 2, "public_last", 2))
        self.assertEqual(first["seat"], 5)
        self.assertTrue(first["holder_had_alternative"])

    def test_three_original_standard_counts_consistent_with_cut_oracle(self):
        for players in (4, 5, 6):
            for seed in range(203040000, 203040025):
                cards = deal(players, Random(seed + players * 1000))
                self.assertEqual(tuple(map(len, cards)),
                                 {4: (8, 8, 7, 7),
                                  5: (6,)*5, 6: (5,)*6}[players])
                self.assertEqual(Counter(v for hand in cards for v in hand),
                                 Counter({v: 3 for v in range(1, 11)}))
                won, trace = play(cards, lowest_useful, Random(seed),
                                  trace=True, cards_per_turn=1)
                events = first_extinction(cards, trace)
                self.assertEqual(bool(events), not won)
                assert (len(trace) >= CUT[players] or won)
                oracle = audit_game(cards, won, trace, players, True)
                self.assertFalse(won and oracle["missing"])
                if events and events[0]["round"] <= CUT[players]:
                    self.assertTrue(oracle["missing"])
                if oracle["missing"]:
                    self.assertTrue(events[0]["round"] <= CUT[players])
                if events:
                    first = events[0]
                    self.assertTrue(1 <= first["rank"] <= 10)
                    self.assertTrue(first["target_after"] <= first["rank"])
                    self.assertEqual(first["prior_public_copies"] +
                                     first["copies_played_this_round"], 3)

    def test_public_rule_validation_catches_modified_trace(self):
        cards = deal(4, Random(904))
        _, trace = play(cards, lowest, trace=True)
        corrupted = list(trace)
        before, moves, after = corrupted[0]
        corrupted[0] = (before, moves, after + 1)
        with self.assertRaises(AssertionError):
            first_extinction(cards, corrupted)

    def test_exact_p_and_early_completion(self):
        self.assertEqual(pair_p(5, 0), 0.0625)
        self.assertEqual(pair_p(3, 3), 1.0)
        self.assertEqual(pair_p(0, 0), 1.0)
        # A winning trace must never have irrevocable required-rank death.
        for players in (4, 5, 6):
            for k in range(100):
                hands = deal(players, Random(40004000 + players*1000 + k))
                won, trace = play(hands, lowest_useful, trace=True)
                if won:
                    self.assertFalse(first_extinction(hands, trace))


if __name__ == "__main__":
    unittest.main()
