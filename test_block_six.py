"""Skeptical checks of exact six-player paired contingency improvement."""
from random import Random
import unittest

from block_six import BlockSix, public_block_plan
from evolved_codebook import BookSix
from game import deal, play
from joint_six import JointSix, nominated_seats, public_team_plan
from final_round_reservation import independent_replay


class BlockSixTests(unittest.TestCase):
    def history(self, seed):
        cards = deal(6, Random(seed))
        won, trace = play(cards, BookSix(), trace=True, cards_per_turn=1)
        self.assertEqual(won, independent_replay(cards, trace)>10)
        self.assertGreaterEqual(len(trace),3)
        return trace[:3]

    def test_independent_world_normalization_and_noninferiority(self):
        gains = []
        for seed in range(89100000,89100016):
            history = self.history(seed)
            self.assertLessEqual(history[-1][2],10)
            seats, old, diag = public_team_plan(history)
            independent_seats, block, data = public_block_plan(history)
            self.assertEqual(seats,independent_seats)
            self.assertEqual(data[0],diag[2])
            self.assertEqual(data[3],diag[3])
            self.assertGreaterEqual(data[1],data[0])
            if not old:
                self.assertEqual(block,{})
                continue
            for player in seats:
                self.assertEqual(set(old[player]),set(block[player]))
                for pair, move in block[player].items():
                    self.assertIn(move,pair)
            gains.append(data[1]-data[0])
        # A real first-three-round transcript exhibits a coordination trap.
        self.assertGreater(max(gains),0)

    def test_no_private_information_or_one_card_violation(self):
        original = [deal(6,Random(seed)) for seed in range(89100000,89100005)]
        for hands in original:
            for strategy in (JointSix(),BlockSix()):
                victory, trace = play(hands,strategy,trace=True,cards_per_turn=1)
                self.assertEqual(victory,independent_replay(hands,trace)>10)
                for before,moves,after in trace:
                    self.assertEqual({p for p,_ in moves},set(range(6)))
                    self.assertEqual(len(moves),6)
                if len(trace)>3 and trace[2][2]<=10:
                    nominated=nominated_seats(trace[2][2])
                    public_only=public_block_plan(trace[:3])[1]
                    if public_only:
                        for p in nominated:
                            self.assertIn(p,public_only)


if __name__=="__main__":
    unittest.main()
