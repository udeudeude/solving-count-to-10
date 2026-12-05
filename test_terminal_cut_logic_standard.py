"""Independent 2**n SAT-cut checker versus source-game terminal oracle."""
import unittest
from random import Random
from game import deal,play,lowest
from terminal_ceiling_standard import (
    physical_two_card_state,winning_terminal_profiles,opening_length)
from terminal_cut_logic_standard import cut_witnesses,satisfiable_profiles


class TerminalCutTests(unittest.TestCase):
    def test_intuitive_five_player_two_round_example(self):
        residual=((1,6),(2,7),(3,8),(4,9),(5,10))
        self.assertIn(6,cut_witnesses(residual,1,(0,0,0,0,0)))
        self.assertNotIn((1,1,1,1,1),satisfiable_profiles(residual,1))
        self.assertIn((0,0,0,0,0),satisfiable_profiles(residual,1))

    def test_all_cut_solutions_equal_game_advance_oracle(self):
        counts={5:0,6:0}
        for players in (5,6):
            for seed in range(468000000+players*1000,468000400+players*1000):
                hands=deal(players,Random(seed))
                _,hist=play(hands,lowest,Random(seed+10_000_000),
                             trace=True,cards_per_turn=1)
                if len(hist)<=opening_length(players):continue
                residual,t=physical_two_card_state(
                    hands,hist[:opening_length(players)])
                expected=set(winning_terminal_profiles(residual,t))
                got=satisfiable_profiles(residual,t)
                self.assertEqual(expected,set(got),(players,seed,t))
                counts[players]+=1
                if counts[players]>=50:break
            self.assertEqual(counts[players],50)

    def test_illegal_hypotheses_rejected(self):
        with self.assertRaises(ValueError):
            cut_witnesses(((1,2),)*5,0,(0,)*5)
        with self.assertRaises(ValueError):
            cut_witnesses(((1,2),)*5,1,(0,)*4)
        with self.assertRaises(ValueError):
            cut_witnesses(((1,2),)*6,1,(0,0,2,0,0,0))


if __name__=="__main__":
    unittest.main()
