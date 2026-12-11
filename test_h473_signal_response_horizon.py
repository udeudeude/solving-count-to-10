"""Skeptical executable physical and information-horizon tests for H473."""
import unittest
from random import Random
from collections import Counter
from game import deal, play
from h473_signal_response_horizon import (
    LIMIT, EARLY, LATE, STARTS, response_hand_sizes,
    possible_choices_after_signal, offline_order_swap, observe_block)


class H473ResponseTests(unittest.TestCase):
    def test_exact_forced_final_no_possible_choices_in_five_six(self):
        for n in (5,6):
            self.assertEqual(response_hand_sizes(n,LATE[n]),(1,)*n)
            self.assertEqual(possible_choices_after_signal(n,LATE[n]),())
            self.assertEqual(response_hand_sizes(n,EARLY[n]),(2,)*n)
            self.assertEqual(possible_choices_after_signal(n,EARLY[n]),
                             tuple(range(n)))
        self.assertEqual(response_hand_sizes(4,LATE[4]),(2,2,1,1))
        self.assertEqual(possible_choices_after_signal(4,LATE[4]),(0,1))

    def test_endgame_actions_forced_despite_different_policies(self):
        # Arbitrary legitimate prefixes of actual original full games.
        for n in (4,5,6):
            for k in range(50):
                seed=20408100000+n*1000+k
                hands=deal(n,Random(seed))
                rem=[list(h) for h in hands]
                steps=LIMIT[n]-1
                for _ in range(steps):
                    moves=[(j,min(h)) for j,h in enumerate(rem)]
                    for j,c in moves: rem[j].remove(c)
                for j,h in enumerate(rem):
                    self.assertEqual(len(h),2 if n==4 and j<2 else 1)
                    if n in (5,6):
                        self.assertEqual({h[0],h[-1]},set(h))

    def test_original_deck_swap_independent_of_progress(self):
        checked=Counter()
        for n in (4,5,6):
            for seed in range(45):
                hands=deal(n,Random(n*30000+seed))
                for target in range(3,11):
                    for seat,h in enumerate(hands):
                        olds=sorted(set(v for v in h if v<target))
                        if len(olds)<2: continue
                        stages,rest=offline_order_swap(
                            hands,target,seat,olds[0],olds[1])
                        self.assertEqual(len(stages),2)
                        self.assertEqual(sum(map(len,rest)),30-2*n)
                        checked[n]+=1
        self.assertTrue(all(checked[n]>50 for n in (4,5,6)))

    def test_fresh_original_small_observation(self):
        for n in (4,5,6):
            res=observe_block(n,STARTS[n][0],2)
            self.assertEqual(res["games"],2)
            self.assertTrue(res["complete_physical_independent_replay"])
            self.assertEqual(len(bytes.fromhex(res["win_flags_hex"])),2)
            self.assertEqual(res["counts"]["late"]["games"],2)
            if n in (5,6):
                self.assertEqual(
                    res["counts"]["late"].get(
                        "structurally_has_flexible_receiver",0),0)


if __name__=="__main__":
    unittest.main()
