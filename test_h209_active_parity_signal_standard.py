"""Independent adversarial H209 checks on original one-card engine."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from h186_count_certificate_standard import CHARTERS, SIZES
from h202_zero_claim_rescue_standard import H202ZeroClaimCharter
from h209_active_parity_signal_standard import (
    H209Signal, MODES, positive_parity, outsiders, claimant, missing_seat,
    choose_collateral, validate, physical, VALIDATION_STARTS, PHYSICAL_STARTS
)
from final_round_reservation import independent_replay


class H209SkepticalTests(unittest.TestCase):
    def test_original_one_card_all_counts_and_unequal_hands(self):
        for n in (4,5,6):
            self.assertEqual(len(SIZES[n]),n)
            for seed in range(45):
                original=deal(n,Random(1476000000+n*1000+seed))
                self.assertEqual(tuple(map(len,original)),SIZES[n])
                self.assertEqual(Counter(x for h in original for x in h),
                                 Counter({x:3 for x in range(1,11)}))
                for mode in MODES:
                    won,hist=play(original,H209Signal(n,mode),
                                  Random(seed+10000000),trace=True,
                                  cards_per_turn=1)
                    self.assertEqual((independent_replay(original,hist)>10),won)
                    for rnd,(_target,moves,_after) in enumerate(hist):
                        expected=tuple(s for s,h in enumerate(original)
                                       if len(h)>rnd)
                        self.assertEqual(tuple(s for s,_v in moves),expected)

    def test_first_round_rank_one_claims_unchanged_for_every_sample(self):
        for n in (4,5,6):
            base=H202ZeroClaimCharter(n)
            for seed in range(240):
                physical=deal(n,Random(1476100000+n*1000+seed))
                original=tuple(base(tuple(h),1,(),s,Random(0))
                               for s,h in enumerate(physical))
                for mode in MODES:
                    changed=tuple(H209Signal(n,mode)(tuple(h),1,(),s,Random(0))
                                  for s,h in enumerate(physical))
                    self.assertEqual(tuple(s for s,v in enumerate(changed) if v==1),
                                     tuple(s for s,v in enumerate(original) if v==1))
                    for s,v in enumerate(changed):
                        self.assertIn(v,physical[s])
                        if s not in CHARTERS[n] and physical[s].count(1)<2:
                            self.assertNotEqual(v,1)

    def test_parity_signal_selected_when_physically_available(self):
        for mode in MODES:
            for has_one in (False,True):
                desired=positive_parity(mode) if has_one else 1-positive_parity(mode)
                hand=(1,2,3,4,5,6) if has_one else (2,3,4,5,6)
                move=choose_collateral(hand,mode,has_one)
                self.assertEqual(move%2,desired)
                self.assertNotEqual(move,1)
            self.assertRaises(AssertionError,choose_collateral,(1,),mode,True)

    def test_fallible_public_negative_label_not_fake_proof(self):
        for n in (5,6):
            zero=0
            wrong=0
            for seed in range(1000):
                physical=deal(n,Random(1476200000+n*1000+seed))
                for mode in MODES:
                    policy=H209Signal(n,mode)
                    moves=tuple((s,policy(tuple(h),1,(),s,Random(0)))
                                for s,h in enumerate(physical))
                    if any(v==1 for _s,v in moves):
                        continue
                    zero+=1
                    intended=claimant(n,moves,mode)
                    self.assertIn(intended,outsiders(n))
                    guess=missing_seat(n,moves,mode)
                    if guess is not None and 1 in physical[guess]:
                        wrong+=1
            self.assertGreater(zero,50)
            # Rare false labels need not occur in a small random sample.
            self.assertGreaterEqual(wrong,0)

        # Construct exact full-deck counterexamples rather than relying on
        # improbable Monte Carlo occurrences. One empty seat has ONLY evens
        # and a holder has ONLY odds to spend: a unique observed odd label
        # falsely identifies that holder as the rank-one-empty player.
        adversarial = {
            5: (
                (3,5,6,7,8,9),
                (2,2,4,6,8,10),       # actual empty, forced even
                (1,3,3,5,7,9),        # actual holder, forced odd
                (1,2,4,6,8,10),
                (1,4,5,7,9,10),
            ),
            6: (
                (3,5,7,9,10),
                (3,5,7,9,10),
                (2,4,6,8,10),         # actual empty, forced even
                (1,3,5,7,9),          # actual holder, forced odd
                (1,2,4,6,8),
                (1,2,4,6,8),
            ),
        }
        for n,physical in adversarial.items():
            self.assertEqual(tuple(map(len,physical)),SIZES[n])
            self.assertEqual(Counter(v for h in physical for v in h),
                             Counter({v:3 for v in range(1,11)}))
            rule=H209Signal(n,"even_holder")
            moves=tuple((s,rule(tuple(h),1,(),s,Random(0)))
                        for s,h in enumerate(physical))
            self.assertFalse(any(v==1 for _s,v in moves))
            wrong=missing_seat(n,moves,"even_holder")
            self.assertEqual(wrong,2 if n==5 else 3)
            self.assertIn(1,physical[wrong])

    def test_small_unseen_cohorts_and_paired_validity(self):
        for n in (4,5,6):
            a=validate(n,VALIDATION_STARTS[n][0],70)
            self.assertGreater(a["zero_worlds"],0)
            feasible,actual=physical(n,PHYSICAL_STARTS[n][0],5,audit=5)
            for m in ("fixed",)+MODES:
                self.assertEqual(len(feasible[m]),5)
                self.assertEqual(len(actual[m]),5)
                self.assertLessEqual(sum(actual[m]),sum(feasible[m]))


if __name__=="__main__":
    unittest.main()
