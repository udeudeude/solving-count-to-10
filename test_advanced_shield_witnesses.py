"""Independent, fixed-seed physical counterfactuals for advanced shield rescues.

These seeds were first observed in prospective holdouts, not selected as
development parameters. They are tests of mechanism, NOT additional samples.
"""
from collections import Counter
from random import Random
import unittest

from advanced_early_shield_standard import AdvancedEarlyShield
from game import deal, play
from final_round_reservation import independent_replay
from last_copy_shield_standard import champion


RESCUES = (
    (5, 392500608, "obsolete"),
    (5, 393500259, "obsolete"),
    (6, 392600238, "safe"),
    (6, 393600293, "safe"),
)


class TestAdvancedShieldWitnesses(unittest.TestCase):
    def test_first_divergence_and_terminal_rescue(self):
        for n, seed, ordering in RESCUES:
            with self.subTest(players=n, seed=seed):
                hands = deal(n, Random(seed))
                base = champion(n)
                shield = AdvancedEarlyShield(n, base, ordering)
                old, former = play(hands, base, Random(seed+10_000_000),
                                   trace=True, cards_per_turn=1)
                new, latter = play(hands, shield, Random(seed+10_000_000),
                                   trace=True, cards_per_turn=1)
                self.assertFalse(old)
                self.assertTrue(new)
                self.assertEqual(independent_replay(hands, former)>10, old)
                self.assertEqual(independent_replay(hands, latter)>10, new)
                i = next(j for j, (a, b) in enumerate(zip(former, latter))
                         if a != b)
                self.assertEqual(former[:i], latter[:i])
                self.assertEqual(former[i][0], latter[i][0])
                spent = Counter(v for _, moves, _ in former[:i]
                                for _, v in moves)
                old_moves = dict(former[i][1])
                new_moves = dict(latter[i][1])
                changed = [(seat, v, new_moves[seat])
                           for seat, v in old_moves.items()
                           if new_moves[seat] != v]
                self.assertTrue(changed)
                for seat, v, substitute in changed:
                    self.assertEqual(spent[v], 2)
                    self.assertGreaterEqual(v, former[i][0]+n)
                    self.assertIn(substitute, hands[seat])
                    self.assertNotEqual(substitute, v)
                print("SHIELD_RESCUE_WITNESS", n, seed, ordering,
                      "round",i,"target",former[i][0],
                      "replacement",changed,
                      "old_final",former[-1][2],
                      "new_final",latter[-1][2],flush=True)


if __name__ == "__main__":
    unittest.main()
