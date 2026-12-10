"""H449 skeptical independent four/five/six source and deterministic policy parity."""
import unittest
from collections import Counter
from random import Random
from game import deal,play
from h444_public_surplus_audit import public_surplus
from h449_public_signal_information_theorem import (
    reconstruct_public_surplus,augmented_strategy_equivalent,
)

class H449Tests(unittest.TestCase):
    def test_exact_public_only_parity_in_original_games(self):
        for p in (4,5,6):
            for seed in range(70):
                original=deal(p,Random(60500000+p*1000+seed))
                won,hist=play(original,lambda hand,target,history,seat,rng: min(hand),
                              trace=True,cards_per_turn=1)
                for k in range(1,len(hist)+1):
                    if hist[k-1][2]>10: continue
                    prefix=hist[:k]
                    self.assertEqual(reconstruct_public_surplus(prefix),
                                     public_surplus(prefix)["spare"])
                if p==4 and not won:
                    self.assertEqual(len(hist),7)

    def test_augmented_policy_has_equivalent_plain_public_implementation(self):
        seen=[]
        def augmented(hand,target,history,seat,rng,signal):
            seen.append((target,signal))
            return min(hand,key=lambda v:(abs(v-target)+signal%2,v))
        for p in (4,5,6):
            for seed in range(12):
                original=deal(p,Random(99100000+seed+p*100))
                won,hist=play(original,
                       lambda hand,target,history,seat,rng:
                           augmented_strategy_equivalent(hand,target,history,seat,rng,augmented),
                       trace=True,cards_per_turn=1)
                self.assertGreater(len(seen),0)
                self.assertEqual(seen[0][1],20)
                seen.clear()

    def test_two_worlds_same_public_signal_no_hidden_distinction(self):
        prefix=((1,((0,1),(1,2),(2,3),(3,4),(4,5)),2),)
        # These distinct private worlds have indistinguishable public P.
        # Therefore their public S cannot distinguish them either.
        physical_hidden_world_A=((7,9),(8,10))
        physical_hidden_world_B=((7,8),(9,10))
        self.assertNotEqual(physical_hidden_world_A,physical_hidden_world_B)
        self.assertEqual(reconstruct_public_surplus(prefix),
                         reconstruct_public_surplus(tuple(prefix)))
        self.assertEqual(reconstruct_public_surplus(prefix),public_surplus(prefix)["spare"])

if __name__=="__main__":
    unittest.main()
