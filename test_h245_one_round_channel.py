"""Skeptical H245 proof and original 4/5/6 one-card checks."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from standard_champions import champion_standard
from h245_one_round_channel import (
    SIZES, STARTS, advance, policy_blind_reference, one_seat_formula_six,
    private_monopolies, audit_free_obsolete_substitution, inspect, cohort,
)


class H245Tests(unittest.TestCase):
    def test_exact_policy_blind_four_five_six_slots(self):
        self.assertEqual(policy_blind_reference(SIZES[4]),(57204,89700))
        self.assertEqual(policy_blind_reference(SIZES[5]),(40150,75900))
        self.assertEqual(policy_blind_reference(SIZES[6]),(28116,63756))
        self.assertAlmostEqual(one_seat_formula_six(),0.07914549218897055)
        self.assertAlmostEqual(28116/63756,0.4409937888198758)

    def test_six_round_zero_has_no_obsolete_options(self):
        self.assertEqual(tuple(v for v in range(1,11) if v<1),())
        self.assertEqual(max(SIZES[6])-3,2)
        self.assertEqual(max(SIZES[5])-3,3)
        self.assertEqual(max(SIZES[4])-3,5)

    def test_counts_duplicate_target_fails(self):
        self.assertEqual(advance(1,(1,2,3,4,4,8)),4)
        self.assertEqual(advance(3,(1,1,2,2,3,3)),3)
        self.assertEqual(advance(3,(1,2,3,4,5,5)),5)

    def test_private_monopoly_uses_only_own_and_public(self):
        self.assertEqual(private_monopolies((10,8,5),Counter({10:2,8:1}),7),(10,))
        self.assertEqual(private_monopolies((8,8,5),Counter({8:1}),7),(8,))

    def test_full_original_six_early_junk_counterfactual(self):
        hands = [[1,2,3,4,5], [1,6,7,8,9], [2,6,7,8,9],
                 [1,3,4,5,10], [2,3,4,5,10], [6,7,8,9,10]]
        self.assertEqual(Counter(v for hand in hands for v in hand),
                         Counter({v:3 for v in range(1,11)}))
        def scripted(hand,target,history,seat,rng):
            if len(history)==0:
                return (3,1,2,10,10,6)[seat]
            if len(history)==1:
                return (1,6,6,1,2,7)[seat]
            return min(hand)
        won,history = play(hands,scripted,Random(245),trace=True,cards_per_turn=1)
        self.assertEqual(history[0][2],4)
        self.assertEqual(history[1][0],4)
        self.assertEqual(dict(history[1][1])[0],1)
        self.assertIsInstance(audit_free_obsolete_substitution(
            hands,history,1,0,2),bool)
        stats,witness = inspect(6,hands,history,won)
        self.assertGreaterEqual(stats["fully_replayed_free_counterfactuals"],1)
        self.assertIn("early_free",witness)

    def test_actual_champion_original_deals_and_no_hidden_leaks(self):
        for n in (4,5,6):
            for k in range(4):
                seed=24500000+n*100+k
                hands=deal(n,Random(seed))
                self.assertEqual(tuple(map(len,hands)),SIZES[n])
                won,history=play(hands,champion_standard(n),
                                 Random(seed+10000000),trace=True,cards_per_turn=1)
                stats,_=inspect(n,hands,history,won)
                self.assertEqual(stats["games"],1)
                self.assertEqual(stats["actual_wins"],int(won))
                if n==6:
                    self.assertEqual(stats["round_0_candidate_seats"],0)
                    self.assertEqual(stats["round_2_candidate_seats"],0)

    def test_seed_and_sample_registration(self):
        for n in (4,5,6):
            out=cohort(n,STARTS[n][0],2)
            self.assertEqual(out["games"],2)
            with self.assertRaises(ValueError):
                cohort(n,STARTS[n][0]+1,2)


if __name__=="__main__":
    unittest.main()
