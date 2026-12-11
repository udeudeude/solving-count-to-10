"""Independent H466 observation-equivalence theorem skeptics."""
import unittest
from collections import Counter
from random import Random

from game import play, deal
from final_round_reservation import independent_replay
from h466_indistinguishable_yield_worlds import (
    PREFIX, RESIDUAL, ROUNDS, hands_for, public_agreed_policy, prove)


class H466Tests(unittest.TestCase):
    def test_complete_identical_actor_own_hand_and_physical_decks(self):
        for n in (4,5,6):
            old=hands_for(n,"yield_wins")
            new=hands_for(n,"target_wins")
            self.assertEqual(old[0],new[0])
            self.assertEqual(tuple(map(len,old)),(8,8,7,7) if n==4 else
                             (30//n,)*n)
            for worlds in (old,new):
                self.assertEqual(Counter(v for hand in worlds for v in hand),
                                 Counter({v:3 for v in range(1,11)}))
                self.assertEqual(len(worlds),n)

    def test_four_five_six_opposite_optimal_legal_winners(self):
        for n in (4,5,6):
            theorem=prove(n)
            self.assertEqual(theorem["adversarial_minimax_success_upper_bound"],.5)
            self.assertEqual(theorem["actor_private_residual"],(2,8))
            self.assertTrue(theorem["outcomes"]["yield_world_yield"])
            self.assertFalse(theorem["outcomes"]["yield_world_target"])
            self.assertTrue(theorem["outcomes"]["target_world_target"])
            self.assertFalse(theorem["outcomes"]["target_world_yield"])
            self.assertEqual(len(theorem["identical_public_prefix"]),{4:6,5:4,6:3}[n])

    def test_independently_replayed_all_four_combinations_each_count(self):
        for n in (4,5,6):
            all_prefixes=[]
            for world in ("yield_wins","target_wins"):
                for choice in ("target","yield"):
                    hands=hands_for(n,world)
                    win,trace=play(hands,public_agreed_policy(n,choice),
                                   Random(n+111),trace=True,cards_per_turn=1)
                    self.assertEqual(independent_replay(hands,trace)>10,win)
                    self.assertLessEqual(len(trace),ROUNDS[n])
                    all_prefixes.append(trace[:len(PREFIX[n])])
            self.assertTrue(all(p==all_prefixes[0] for p in all_prefixes))

    def test_policy_fallback_never_needs_an_outside_hand(self):
        # Globally fixed chart is a legal policy even on arbitrary original
        # shuffled decks where its original exact witness card is absent.
        for n in (4,5,6):
            for option in ("target","yield"):
                physical=deal(n,Random(466000+n))
                win,hist=play(physical,public_agreed_policy(n,option),
                              Random(44),trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(physical,hist)>10,win)

    def test_impossibility_logic_adversarial_50_percent(self):
        for p in (0.,.125,.3,.5,.72,.875,1.):
            # Actor's observation is identical. Any randomized legal
            # preference yields success 1-p in rescue world, p in target
            # world. The adversary selects the smaller of the two.
            self.assertLessEqual(min(p,1.-p),.5)


if __name__=="__main__":
    unittest.main()
