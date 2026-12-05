"""Versioned reproducibility checks for current 4/5/6 STANDARD champions."""
import unittest
from random import Random

from game import deal,play
from final_round_reservation import independent_replay
from standard_champions import champion_standard, CHAMPION_EVIDENCE
from dual_late_four import DualLateFour
from public_team_five import PublicTeamFive
from policy_conditioned_posterior import actual_shield


class ChampionRegistryTests(unittest.TestCase):
    def test_exact_named_policies_and_references(self):
        self.assertEqual(set(CHAMPION_EVIDENCE),{4,5,6})
        four=champion_standard(4)
        five=champion_standard(5)
        six=champion_standard(6)
        self.assertIsInstance(four,DualLateFour)
        self.assertEqual(four.first_seat,1)
        self.assertEqual(five,PublicTeamFive("best",3,"shield"))
        self.assertEqual(type(six),type(actual_shield(6)))
        for n in (3,7):
            with self.assertRaises(ValueError): champion_standard(n)
    def test_original_source_engine_replay_and_private_boundaries(self):
        for players in (4,5,6):
            policy=champion_standard(players)
            for seed in (523500000+players*1000+i for i in range(5)):
                hands=deal(players,Random(seed))
                win,history=play(hands,policy,Random(seed+10_000_000),
                                  cards_per_turn=1,trace=True)
                self.assertEqual(win,independent_replay(hands,history)>10,
                                 (players,seed))
                for i,(_before,moves,_after) in enumerate(history):
                    active=tuple(p for p,h in enumerate(hands) if len(h)>i)
                    self.assertEqual(tuple(p for p,_ in moves),active)
                    self.assertEqual(len(moves),len(active))


if __name__=="__main__":unittest.main()
