"""Skeptical H119 source, H116 rescue witnesses, and nonregression guards."""
import unittest
from random import Random
from anonymous_terminal_standard import AnonymousTerminal
from exact_public_team_six import ExactPublicTeamSix
from final_round_reservation import independent_replay
from game import deal,play
from h119_safe_exact_six import policies
from standard_champions import champion_standard, pre_h116_six


class H119CertifiedExactTests(unittest.TestCase):
    def test_policy_identity_and_unchanged_opening(self):
        arms=policies()
        self.assertIsInstance(arms["h119_certified_exact"],AnonymousTerminal)
        self.assertIsInstance(arms["h119_certified_exact"].reference,ExactPublicTeamSix)
        self.assertIsInstance(champion_standard(6),AnonymousTerminal)
        self.assertEqual(type(pre_h116_six()),type(arms["old_shield"]))
        for seed in (945600022,946600003,946600006,955600794,956602669):
            physical=deal(6,Random(seed))
            observed={}
            for name,policy in arms.items():
                won,history=play(physical,policy,Random(seed+10_000_000),
                                  cards_per_turn=1,trace=True)
                self.assertEqual(independent_replay(physical,history)>10,won)
                observed[name]=(won,history)
            self.assertEqual(len(set(tuple(v[1][:3]) for v in observed.values())),1)
            self.assertFalse(observed["old_shield"][0] and
                             not observed["h116_champion"][0])
            self.assertFalse(observed["h118_exact"][0] and
                             not observed["h119_certified_exact"][0])

    def test_distinct_seed_private_action_legality(self):
        arms=policies()
        for seed in range(971600000,971600012):
            physical=deal(6,Random(seed))
            for policy in arms.values():
                won,trace=play(physical,policy,Random(seed+10_000_000),
                               cards_per_turn=1,trace=True)
                self.assertEqual(independent_replay(physical,trace)>10,won)
                self.assertTrue(all(len(moves)==6 for _,moves,_ in trace))


if __name__=="__main__": unittest.main()
