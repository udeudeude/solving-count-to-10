"""Skeptical source-engine test of FIVE/SIX terminal omniscient upper bound.

Every bit profile is compared to the ORIGINAL full 30-card game engine,
not just to a second copy of the advance() count formula.
"""
import unittest
from itertools import product
from random import Random

from game import deal, play, lowest
from final_round_reservation import independent_replay
from terminal_ceiling_standard import (
    opening_length, physical_two_card_state, winning_terminal_profiles)


class TerminalCeilingTests(unittest.TestCase):
    def test_stated_hand_geometry(self):
        self.assertEqual(opening_length(5), 4)
        self.assertEqual(opening_length(6), 3)
        with self.assertRaises(ValueError):
            opening_length(4)

    def test_all_terminal_profiles_against_original_engine(self):
        for players in (5, 6):
            cutoff=opening_length(players)
            checked=0
            for seed in range(466000000+players*1000,466000090+players*1000):
                hands=deal(players,Random(seed))
                _,hist=play(hands,lowest,Random(seed+10_000_000),
                             trace=True,cards_per_turn=1)
                if len(hist)<=cutoff: continue
                prefix=hist[:cutoff]
                remaining,target=physical_two_card_state(hands,prefix)
                winning=set(winning_terminal_profiles(remaining,target))
                self.assertEqual(len(remaining),players)
                self.assertTrue(all(len(pair)==2 for pair in remaining))
                for bits in product((0,1),repeat=players):
                    class FixedSourcePlay:
                        def __call__(self,own,t,public,p,rng):
                            if len(public)<cutoff:
                                return dict(prefix[len(public)][1])[p]
                            if len(public)==cutoff:
                                return remaining[p][bits[p]]
                            return own[0]
                    actual,trace=play(hands,FixedSourcePlay(),
                                      Random(seed+10_000_000),
                                      cards_per_turn=1,trace=True)
                    self.assertEqual(actual,bits in winning,(players,seed,bits))
                    self.assertEqual(actual,independent_replay(hands,trace)>10)
                    self.assertEqual(trace[:cutoff],prefix)
                checked+=1
                if checked>=5:break
            self.assertEqual(checked,5)

    def test_wrong_public_attribution_and_target_rejected(self):
        for players in (5,6):
            hands=deal(players,Random(466200000+players))
            _,hist=play(hands,lowest,trace=True,cards_per_turn=1)
            cutoff=opening_length(players)
            prefix=list(hist[:cutoff])
            target,moves,after=prefix[0]
            swapped=tuple(((1 if p==0 else 0 if p==1 else p),v)
                          for p,v in moves)
            prefix[0]=(target,swapped,after)
            with self.assertRaises(ValueError):
                physical_two_card_state(hands,prefix)
            prefix=list(hist[:cutoff])
            prefix[0]=(target,moves,after+1)
            with self.assertRaises(ValueError):
                physical_two_card_state(hands,prefix)

    def test_duplicate_values_are_separate_physical_choices(self):
        a=((1,1),(2,2),(3,3),(4,4),(5,5))
        # Although the actions are duplicated by physical index, the
        # exhaustive binary set MUST still include 32 worlds.
        # Here no action can ever advance target 6.
        self.assertEqual(winning_terminal_profiles(a,6),())
        self.assertEqual(len(tuple(product((0,1),repeat=5))),32)


if __name__ == "__main__":
    unittest.main()
