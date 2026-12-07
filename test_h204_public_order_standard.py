"""Skeptical public-order H204 policy and frozen evaluation separations."""
import unittest
from collections import Counter
from random import Random

from game import deal,play
from h186_count_certificate_standard import SIZES
from h203_passive_collateral_standard import (
    outside, public_claimant, TRAIN_START, TRAIN_COUNT,
)
from h204_public_order_standard import (
    simple_model,policies,VALIDATION_STARTS,PHYSICAL_STARTS,
)
from final_round_reservation import independent_replay


class H204SourceSkeptic(unittest.TestCase):
    def test_public_order_rank_rule(self):
        for n in (5,6):
            sample=tuple((s,(s%4)+2) for s in range(n))
            relevant=[(s,v) for s,v in sample if s in outside(n)]
            self.assertEqual(
                public_claimant(n,sample,simple_model(n,"highest")),
                min(s for s,v in relevant if v==max(v for _,v in relevant)))
            self.assertEqual(
                public_claimant(n,sample,simple_model(n,"lowest")),
                min(s for s,v in relevant if v==min(v for _,v in relevant)))
        with self.assertRaises(ValueError):
            simple_model(3,"highest")
        with self.assertRaises(ValueError):
            simple_model(5,"undefined")

    def test_original_physical_game_and_no_played_card_twice(self):
        for n in (4,5,6):
            for j in range(14):
                seed=1180000000+10000*n+j
                hands=deal(n,Random(seed))
                self.assertEqual(tuple(map(len,hands)),SIZES[n])
                self.assertEqual(Counter(v for h in hands for v in h),
                                 Counter({k:3 for k in range(1,11)}))
                for name in ("highest","lowest","trained","fixed"):
                    won,hist=play(hands,policies(n)[name],
                                  Random(seed+10000000),trace=True,
                                  cards_per_turn=1)
                    self.assertEqual(independent_replay(hands,hist)>10,won)
                    self.assertTrue(all(
                        tuple(s for s,_v in moves)==tuple(
                            s for s,h in enumerate(hands) if len(h)>r)
                        for r,(_before,moves,_after) in enumerate(hist)))

    def test_truly_disjoint_untouched_validation_and_physical(self):
        for p in (5,6):
            train=range(TRAIN_START[p],TRAIN_START[p]+TRAIN_COUNT)
            blocks=[range(s,s+40000) for s in VALIDATION_STARTS[p]]
            blocks.extend(range(s,s+1000) for s in PHYSICAL_STARTS[p])
            for i,a in enumerate(blocks):
                self.assertTrue(set(a).isdisjoint(train))
                for b in blocks[:i]:
                    self.assertTrue(set(a).isdisjoint(b))
        self.assertEqual(set(PHYSICAL_STARTS),{4,5,6})


if __name__=="__main__":
    unittest.main()
