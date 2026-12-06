"""SIX STANDARD: an exact physically attainable double-seat escape witness.

Crucially this is an existence proof for game payoff complementarity,
NOT proof that this public prefix follows frozen H126's deterministic opening.
"""
import unittest
from collections import Counter
from game import play, deal
from final_round_reservation import independent_replay

PUBLIC = (
    (4, 5, 2, 3, 1, 8),
    (1, 8, 10, 3, 10, 6),
    (7, 1, 9, 7, 5, 5),
)
RESIDUAL = ((9,9), (4,10), (3,6), (6,7), (2,8), (2,4))
DEFAULT_FOURTH = (9,10,6,6,8,2)
ORIGINAL = tuple(tuple(PUBLIC[r][p] for r in range(3)) + RESIDUAL[p]
                 for p in range(6))


def witness_policy(flip_seats):
    """Precommitted four-round deterministic own-hand/public-only choices."""
    def policy(hand, target, history, player, rng):
        round_index = len(history)
        if round_index < 3:
            return PUBLIC[round_index][player]
        if round_index == 3:
            if player == 1 and 1 in flip_seats:
                return 4
            if player == 4 and 4 in flip_seats:
                return 2
            return DEFAULT_FOURTH[player]
        if len(hand) != 1:
            raise AssertionError("the fifth-round move must be forced")
        return hand[0]
    return policy


class PhysicalComplementarityWitness(unittest.TestCase):
    def test_full_original_engine_four_counterfactuals(self):
        self.assertEqual(Counter(v for h in ORIGINAL for v in h),
                         Counter({rank:3 for rank in range(1,11)}))
        self.assertEqual(tuple(map(len,ORIGINAL)),(5,)*6)
        outputs={}
        for flips in ((),(1,),(4,),(1,4)):
            policy=witness_policy(frozenset(flips))
            won,history=play(ORIGINAL,policy,trace=True,cards_per_turn=1)
            self.assertEqual(len(history),5)
            self.assertEqual(tuple(after for _,_,after in history[:3]),(6,7,7))
            self.assertEqual(history[3][0],7)
            self.assertEqual(history[4][0],7)
            self.assertEqual((independent_replay(ORIGINAL,history)>10),won)
            self.assertTrue(all(
                tuple(p for p,_ in moves)==tuple(range(6))
                for _,moves,_ in history))
            outputs[flips]=won
        self.assertEqual(outputs,{():False,(1,):False,(4,):False,
                                  (1,4):True})
        # Each player independently adheres to one fixed public convention;
        # no policy is given any opponent's unplayed cards.


if __name__ == "__main__":
    unittest.main()
