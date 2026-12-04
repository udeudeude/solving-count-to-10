"""Skeptical tests for public-target-conditioned singleton prefetch."""
import unittest
from random import Random
from game import deal, play
from final_round_reservation import independent_replay
from prefetch_aware_standard import candidate
from selective_prefetch_standard import GATES, SelectivePrefetch, arms


def always_ten(hand, target, history, player, rng):
    return max(hand)


class SelectivePrefetchTests(unittest.TestCase):
    def test_gates_consult_only_attributable_history(self):
        for used in (0,1,2):
            history = tuple(
                (1, ((0,1),(1,2 if i < 2 else 9)), 1)
                for i in range(used))
            # Force exactly two already-revealed successor 2s.
            history = ((1, ((0,2),(1,2)), 1),) + tuple(
                (1, ((0,1),(1,9)), 1) for _ in range(used))
            for name, accepted in GATES.items():
                policy=SelectivePrefetch(always_ten, accepted)
                action=policy((2,9), 1, history, 2, Random(3))
                self.assertEqual(action,2 if used in accepted else 9,
                                 (used,name))
    def test_private_target_blocks_premature_successor(self):
        hist=((1,((0,2),(1,2)),1),)
        for allowed in GATES.values():
            p=SelectivePrefetch(always_ten,allowed)
            self.assertEqual(p((1,2,9),1,hist,2,Random(1)),9)

    def test_known_last_target_is_played(self):
        hist=((1,((0,1),(1,1)),1),)
        p=SelectivePrefetch(always_ten,frozenset())
        self.assertEqual(p((1,8),1,hist,2,Random(1)),1)

    def test_all_gate_identical_to_existing_protocol(self):
        for n in (4,5,6):
            policies=arms(n)
            for seed in range(360400000,360400080):
                hands=deal(n,Random(seed))
                old=play(hands,policies["incumbent"],trace=True,
                         cards_per_turn=1)
                new=play(hands,policies["all"],trace=True,
                         cards_per_turn=1)
                self.assertEqual(old,new,(n,seed))
                self.assertEqual(independent_replay(hands,old[1])>10,old[0])

    def test_policies_one_card_physical_and_four_absence_sound(self):
        for n in (4,5,6):
            for seed in range(360500000,360500045):
                hands=deal(n,Random(seed))
                for name,policy in arms(n).items():
                    won,history=play(hands,policy,trace=True,
                                     cards_per_turn=1)
                    self.assertEqual(independent_replay(hands,history)>10,won)
                    remaining=[list(h) for h in hands]
                    for r,(_before,moves,_after) in enumerate(history):
                        self.assertEqual([s for s,_ in moves],
                                         [s for s,h in enumerate(remaining) if h])
                        for s,v in moves:
                            remaining[s].remove(v)
                        if n == 4:
                            clock=policy.base.baseline
                            absent=clock.public_absences(history[:r+1])
                            for s,hand in enumerate(remaining):
                                self.assertFalse(set(hand)&absent[s],
                                                 (name,seed,r,s,hand,absent[s]))


if __name__=="__main__":
    unittest.main()
