"""H206 independent original-game legality and information-theory checks."""
import unittest
from collections import Counter
from random import Random

from game import deal,play
from h186_count_certificate_standard import SIZES,CountCertificateCharter
from h203_passive_collateral_standard import (
    outside,predeal_model,public_first_round,zero_claim_world,
)
from h206_negative_knowledge_standard import (
    SEEDS,COUNT,_public_predictions, numerical_exact_p,
    fano_bits,upper_error_wilson,four_control,cohort,
)
from final_round_reservation import independent_replay


class H206Skeptical(unittest.TestCase):
    def test_fano_and_paired_statistics(self):
        self.assertAlmostEqual(fano_bits(0),2)
        self.assertAlmostEqual(fano_bits(.75),0,places=10)
        with self.assertRaises(ValueError): fano_bits(.9)
        self.assertEqual(numerical_exact_p(0,0),1.)
        self.assertAlmostEqual(numerical_exact_p(0,5),.0625)
        self.assertAlmostEqual(numerical_exact_p(4,4),1.)
        self.assertGreaterEqual(upper_error_wilson(10,100),.1)
        with self.assertRaises(ValueError): upper_error_wilson(6,3)

    def test_sources_legal_and_heldout_blocks_disjoint(self):
        self.assertEqual(COUNT,40000)
        self.assertEqual(SEEDS[5],(1211500000,1212500000))
        self.assertEqual(SEEDS[6],(1211600000,1212600000))
        four_control(80,1211400000)
        for players in (4,5,6):
            ref=CountCertificateCharter(players,"count_rotate_certificate")
            for j in range(6):
                seed=1211300000+players*100+j
                hands=deal(players,Random(seed))
                self.assertEqual(tuple(map(len,hands)),SIZES[players])
                self.assertEqual(Counter(v for hand in hands for v in hand),
                                 Counter({v:3 for v in range(1,11)}))
                won,hist=play(hands,ref,Random(seed+10000000),
                              trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(hands,hist)>10,won)
                for r,(_before,moves,_after) in enumerate(hist):
                    self.assertEqual(tuple(s for s,v in moves),tuple(
                        s for s,h in enumerate(hands) if len(h)>r))
        with self.assertRaises(ValueError): cohort(6,123,3)
        with self.assertRaises(ValueError): cohort(3,123,3)

    def test_no_actual_private_hands_sent_to_public_decoder(self):
        for players in (5,6):
            ref=CountCertificateCharter(players,"count_rotate_certificate")
            model=predeal_model(players)
            examples=0
            for seed in range(1210300000+players*100,1210300500+players*100):
                hands=deal(players,Random(seed))
                moves=public_first_round(hands,ref)
                if not zero_claim_world(hands,moves,players):
                    continue
                predictions=_public_predictions(players,moves,model)
                self.assertEqual(set(predictions),
                                 {"fixed","lowest_rank","trained_absent","wrong_way_holder"})
                self.assertTrue(all(s in outside(players)
                                    for s in predictions.values()))
                # Decoder has no 'hands' argument; same public transcript
                # always yields exactly the same predictions.
                self.assertEqual(predictions,
                                 _public_predictions(players,tuple(moves),model))
                examples+=1
                if examples==10:break
            self.assertEqual(examples,10)


if __name__=="__main__":unittest.main()
