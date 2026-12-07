"""Skeptical cross-checks of H212 physical-deck conditional exact enumeration."""
import unittest
from fractions import Fraction
from random import Random
from math import comb

from game import deal
from h186_count_certificate_standard import CHARTERS
from h209_active_parity_signal_standard import H209Signal, MODES, outsiders, claimant, missing_seat
from h212_exact_parity_election_standard import (
    EVEN_CARDS, ODD_CARDS, messages, exact_election,
    posterior_pattern_counts, certify_optimal_claimant_decoder,
)


class H212ExactElectionTests(unittest.TestCase):
    def test_original_30_card_parity_counts_and_occupancy(self):
        deck=[v for v in range(2,11) for _ in range(3)]
        self.assertEqual(sum(v%2==0 for v in deck),EVEN_CARDS)
        self.assertEqual(sum(v%2==1 for v in deck),ODD_CARDS)
        for n in (5,6):
            for seed in range(200):
                hands=deal(n,Random(1451000000+n*1000+seed))
                moves=tuple((s,H209Signal(n,"even_holder")(
                    tuple(h),1,(),s,Random(0)))
                    for s,h in enumerate(hands))
                if any(value==1 for _s,value in moves):
                    continue
                outside=outsiders(n)
                missing=[s for s in outside if 1 not in hands[s]]
                self.assertEqual(len(missing),1)
                self.assertEqual(tuple(h.count(1) for i,h in enumerate(hands)
                                      if i in CHARTERS[n]),(0,)*len(CHARTERS[n]))
                even=tuple(sum(v!=1 and v%2==0 for v in hands[s])
                           for s in outside)
                # Test exact parity model on actual physical original decks.
                for mode in MODES:
                    public=tuple((s,H209Signal(n,mode)(
                        tuple(h),1,(),s,Random(0)))
                        for s,h in enumerate(hands))
                    observed=tuple(dict(public)[s]%2==
                                   (0 if mode=="even_holder" else 1)
                                   for s in outside)
                    self.assertEqual(messages(n,mode,
                        outside.index(missing[0]),even),observed)
                    self.assertEqual(claimant(n,public,mode) in missing,
                        (next((i for i,positive in enumerate(observed)
                               if positive),0)==outside.index(missing[0])))

    def test_exact_full_parity_space_totals_and_frozen_independent_fractions(self):
        expected={
            (5,"even_holder"):(Fraction(728737,731952),
                                Fraction(16612861,16646851)),
            (5,"odd_holder"):(Fraction(13894541,13907088),
                              Fraction(1028724,1030141)),
            (6,"even_holder"):(Fraction(34422017,34767720),
                                Fraction(15406171,15531442)),
            (6,"odd_holder"):(Fraction(13865837,13907088),
                              Fraction(13393087,13468327)),
        }
        for n in (5,6):
            for mode in MODES:
                stats,total=exact_election(n,mode)
                self.assertEqual(total,4*comb(27,15))
                self.assertEqual(Fraction(stats["claimant_correct"],total),
                                 expected[(n,mode)][0])
                self.assertEqual(Fraction(stats["missing_correct"],stats["missing_issued"]),
                                 expected[(n,mode)][1])
                self.assertLess(stats["missing_correct"],stats["missing_issued"])
                self.assertGreater(stats["claimant_correct"],total*98//100)

    def test_exact_bayes_optimality_all_sixteen_public_bit_patterns(self):
        # Independent decision-theoretic minimax-over-public-pattern check:
        # the best claimant is any seat with LOWEST posterior probability
        # of being the unique rank-one nonholder.
        for n in (5,6):
            for mode in MODES:
                weights=posterior_pattern_counts(n,mode)
                self.assertEqual(len(weights),2**4)
                won,checked=certify_optimal_claimant_decoder(n,mode)
                self.assertEqual(checked,16)
                s,total=exact_election(n,mode)
                self.assertEqual(won,Fraction(s["claimant_correct"],total))
                for public,missmass in weights.items():
                    first=next((i for i,yes in enumerate(public) if yes),0)
                    self.assertEqual(missmass[first],min(missmass))
                    if not any(public) and (n,mode)!=(6,"odd_holder"):
                        # Exactly one logical public bit string has zero
                        # physical likelihood under these 3 original-deal
                        # variants. Zero-mass patterns cannot be used for
                        # actual decision-theoretic improvements.
                        self.assertEqual(sum(missmass),0)
                    else:
                        self.assertGreater(sum(missmass),0)

    def test_exact_prediction_agrees_with_new_original_deals_within_sampling(self):
        # Analytically exact source should predict independently shuffled
        # original 30-card deck observations. These new seeds are neither
        # H209 validation nor H209 physical cohorts.
        for n in (5,6):
            successes={m:0 for m in MODES}
            zero=0
            for seed in range(12000):
                hands=deal(n,Random(1452000000+n*100000+seed))
                baseline=H209Signal(n,"even_holder")
                first=tuple((s,baseline(tuple(h),1,(),s,Random(0)))
                            for s,h in enumerate(hands))
                if any(v==1 for _s,v in first):
                    continue
                zero+=1
                for mode in MODES:
                    first=tuple((s,H209Signal(n,mode)(
                        tuple(h),1,(),s,Random(0)))
                        for s,h in enumerate(hands))
                    successes[mode]+=int(1 in hands[claimant(n,first,mode)])
            self.assertGreater(zero,1100)
            for mode in MODES:
                stats,total=exact_election(n,mode)
                predicted=stats["claimant_correct"]/total
                observed=successes[mode]/zero
                self.assertLess(abs(observed-predicted),0.012)


if __name__=="__main__":
    unittest.main()
