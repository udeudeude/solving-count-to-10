"""Independent H203 legality, heldout separation, and no hidden-hand inputs."""
import unittest
from random import Random
from collections import Counter

from game import deal, play
from final_round_reservation import independent_replay
from h186_count_certificate_standard import (
    CountCertificateCharter, SIZES, CHARTERS,
)
from h203_passive_collateral_standard import (
    H203PassiveCollateral, fit_model, public_claimant,
    public_first_round, zero_claim_world, outside,
    TRAIN_START, TRAIN_COUNT, VALIDATION_STARTS, PHYSICAL_STARTS,
)


class H203Skeptic(unittest.TestCase):
    def test_original_primary_rules_and_separate_training_ranges(self):
        for players in (4,5,6):
            for k in range(12):
                seed=1190300000+10000*players+k
                hands=deal(players, Random(seed))
                self.assertEqual(tuple(map(len, hands)), SIZES[players])
                self.assertEqual(Counter(v for h in hands for v in h),
                                 Counter({x:3 for x in range(1,11)}))
                rule=H203PassiveCollateral(players)
                won,public=play(hands, rule, Random(seed+10000000),
                                 trace=True, cards_per_turn=1)
                self.assertEqual(independent_replay(hands, public)>10, won)
                self.assertTrue(all(
                    tuple(s for s,_v in moves)==tuple(
                        s for s,h in enumerate(hands) if len(h)>round_id)
                    for round_id,(_before,moves,_after) in enumerate(public)))
        for p in (5,6):
            tr=set(range(TRAIN_START[p],TRAIN_START[p]+TRAIN_COUNT))
            for s in VALIDATION_STARTS[p]+PHYSICAL_STARTS[p]:
                self.assertTrue(tr.isdisjoint(range(s,s+40000)))
            self.assertEqual(len(set(VALIDATION_STARTS[p]+PHYSICAL_STARTS[p])),4)

    def test_public_prediction_no_private_access(self):
        model, total, bits=fit_model(6,1170600000,3000)
        self.assertGreater(total, 0)
        self.assertEqual(set(bits),set(outside(6)))
        for seed in range(1171600000,1171601200):
            hands=deal(6,Random(seed))
            first=public_first_round(
                hands, CountCertificateCharter(6, "count_rotate_certificate"))
            if not zero_claim_world(hands,first,6):
                continue
            chosen=public_claimant(6,first,model)
            rule=H203PassiveCollateral(6,model)
            public=((1,first,1),)
            acts=[rule(tuple(h),1,public,s,Random(0))
                  for s,h in enumerate(hands)]
            self.assertIn(chosen,outside(6))
            self.assertEqual(sum(a==1 for a in acts),
                             int(1 in hands[chosen]))
            if 1 not in hands[chosen]:
                later=((1,first,1),(1,tuple(enumerate(acts)),1))
                residual=[list(h) for h in hands]
                for s, card in enumerate(acts):
                    residual[s].remove(card)  # exactly ONE physical copy
                acts2=[rule(tuple(h),1,later,s,Random(0))
                       for s,h in enumerate(residual)]
                self.assertEqual(sum(a==1 for a in acts2),1)
            # Prediction function never receives the hands; the same
            # public first row always selects the same claimant.
            self.assertEqual(chosen,public_claimant(
                6,tuple(first),model))

    def test_four_zero_claim_certainty(self):
        self.assertEqual(public_claimant(
            4, tuple((s,8) for s in range(4))), 1)
        with self.assertRaises(ValueError):
            H203PassiveCollateral(3)
        with self.assertRaises(ValueError):
            public_claimant(3, ())


if __name__ == "__main__":
    unittest.main()
