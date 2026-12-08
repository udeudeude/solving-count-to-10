"""H280 independent skeptical MILP witness and physical-invariant checks."""
import unittest
from collections import Counter
from random import Random

from game import deal
from h280_exact_omni_milp import (
    STARTS, ADVERSARIAL, check_original, adversarial_hands,
    exact_schedule, SAMPLE, CHALLENGES,
)
from h279_omniscient_feasibility import validate_certificate


class H280IndependentSkeptics(unittest.TestCase):
    def test_binary_feasible_witness_physically_wins_in_all_counts(self):
        for players in (4,5,6):
            for seed in (1981400000 if players==4 else
                         1981500000 if players==5 else 1981600002,
                         2133000000+players):
                hands=deal(players,Random(seed))
                result=exact_schedule(hands,10)
                self.assertEqual(result["status"],0,(players,seed,result))
                won,trace=validate_certificate(hands,result["witness"])
                self.assertTrue(won)
                self.assertTrue(trace)
                for original,order in zip(hands,result["witness"]):
                    self.assertEqual(Counter(original),Counter(order))

    def test_adversarial_card_clustering_and_unequal_four(self):
        for players in (4,5,6):
            expected=(8,8,7,7) if players==4 else (30//players,)*players
            for case in (0,17,59,60,83,119):
                hands=adversarial_hands(players,case)
                self.assertEqual(tuple(map(len,hands)),expected)
                check_original(hands)
                result=exact_schedule(hands,10)
                self.assertEqual(result["status"],0,(players,case,result))
                self.assertTrue(validate_certificate(hands,result["witness"])[0])

    def test_reject_ill_formed_card_ownership(self):
        for players in (4,5,6):
            hands=deal(players,Random(3122000000+players))
            hands[0][0]=99
            with self.assertRaises(ValueError):
                check_original(hands)
            with self.assertRaises(ValueError):
                exact_schedule(hands)

    def test_frozen_original_and_adversarial_study_seeds(self):
        self.assertEqual(SAMPLE,100)
        self.assertEqual(CHALLENGES,120)
        self.assertEqual(set(STARTS),{4,5,6})
        self.assertEqual(set(ADVERSARIAL),{4,5,6})
        for players in (4,5,6):
            a,b=STARTS[players]
            self.assertGreaterEqual(b-a,SAMPLE)
            self.assertNotIn(ADVERSARIAL[players],STARTS[players])


if __name__=="__main__":
    unittest.main()
