"""H208 skeptical original FOUR/FIVE/SIX rules and exact changed posterior."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from exact_belief import prior_play_compatible
from final_round_reservation import independent_replay
from h150_fanout_prefix_ceiling import opening_only
from h186_count_certificate_standard import SIZES
from h203_passive_collateral_standard import outside, predeal_model
from h208_fused_collateral_six import (
    MODES, SLOPE, SEEDS, COUNT, H208FusedCollateralSix,
    fused_model, opening, cohort,
)


class H208Skeptic(unittest.TestCase):
    def test_original_physical_one_card_variants(self):
        for players in (4,5,6):
            for i in range(6):
                hands = deal(players, Random(1248400000 + players*100 + i))
                self.assertEqual(tuple(map(len,hands)),SIZES[players])
                self.assertEqual(Counter(v for h in hands for v in h),
                                 Counter({v:3 for v in range(1,11)}))
                won,history = play(hands,lambda h,t,hi,s,r:min(h),
                                   trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(hands,history)>10,won)
                for round_i,(_b,moves,_a) in enumerate(history):
                    expected=tuple(s for s,h in enumerate(hands) if len(h)>round_i)
                    self.assertEqual(tuple(s for s,_v in moves),expected)

    def test_frozen_scoring_and_private_inputs(self):
        self.assertEqual(SEEDS,(1248600000,1249600000))
        self.assertEqual(COUNT,400)
        self.assertEqual(MODES,("favor_high","favor_low"))
        base = predeal_model(6)
        for mode in MODES:
            model=fused_model(mode)
            for seat in outside(6):
                for value in range(2,11):
                    self.assertAlmostEqual(
                        model[(seat,value)]-base[(seat,value)],
                        SLOPE[mode]*(value-6))
            self.assertIsNot(opening(mode),opening("favor_low" if mode=="favor_high" else "favor_high"))
        with self.assertRaises(ValueError): H208FusedCollateralSix("other")
        with self.assertRaises(ValueError): H208FusedCollateralSix("favor_high",2000)
        with self.assertRaises(ValueError): cohort(123,2,0)

    def test_original_deal_posterior_supports_real_private_pairs(self):
        for mode in MODES:
            ref=opening(mode)
            selected=0
            for seed in range(1248500000,1248500060):
                hands=deal(6,Random(seed))
                target,hist,residual=opening_only(hands,6,ref)
                for seat,pair in enumerate(residual):
                    if len(hist)==3:
                        self.assertTrue(prior_play_compatible(
                            ref,tuple(sorted(pair)),hist,seat))
                won,trace=play(hands,H208FusedCollateralSix(mode),
                               Random(seed+10000000),trace=True,cards_per_turn=1)
                self.assertEqual(trace[:len(hist)],hist)
                self.assertEqual(independent_replay(hands,trace)>10,won)
                selected += int(len(hist)==3 and target<=10)
                if selected>=2: break
            self.assertGreater(selected,0)

    def test_fresh_tiny_seed_pair(self):
        values=cohort(SEEDS[0],2,2)
        self.assertEqual(set(values),{"champion","trained","favor_high","favor_low"})
        self.assertTrue(all(len(bits)==2 for bits in values.values()))


if __name__ == "__main__": unittest.main()
