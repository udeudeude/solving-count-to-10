"""Independent H313 skeptic: polynomial slot count and original one-card replay."""
import unittest
from collections import Counter
from fractions import Fraction
from random import Random

from game import deal, play, random_policy
from standard_champions import champion_standard
from h313_opening_extinction_null import (
    PLAYERS, STARTS, GAMES, AUDIT, exact_uniform_opening,
    private_first_round, summarize_round, cohort,
)


def multiply(a, b, degree):
    result = [0] * (degree + 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            if i+j <= degree:
                result[i+j] += x*y
    return result


def power(poly, exponent, degree):
    res = [1] + [0] * degree
    for _ in range(exponent):
        res = multiply(res, poly, degree)
    return res


def independent_polynomial(players):
    """Second, independent enumeration using unlabelled-rank generating functions.

    A rank with three physical copies has combinatorial polynomial
    1 + 3*x + 3*x**2 + x**3; prohibiting selecting all three removes x**3.
    """
    n = players
    all_rank = [1, 3, 3, 1]
    no_triple = [1, 3, 3]
    all_counts = power(all_rank, 10, n)
    den = all_counts[n]
    future_safe = multiply(power(no_triple, 9, n), all_rank, n)[n]
    all_safe = power(no_triple, 10, n)[n]
    rank_one_selected_exactly_once = multiply(
        power(all_rank, 9, n), [0, 3], n)[n]
    rank_one_safe = multiply(power(no_triple, 9, n), [0, 3], n)[n]
    return {
        "future_rank_triple": Fraction(den-future_safe, den),
        "any_rank_triple": Fraction(den-all_safe, den),
        "uniquely_count_rank_one": Fraction(rank_one_selected_exactly_once, den),
        "uniquely_count_one_without_future_triple":
            Fraction(rank_one_safe, den),
    }


class H313IndependentTests(unittest.TestCase):
    def test_frozen_experiment_and_exact_independent_coefficients(self):
        self.assertEqual(PLAYERS, (4,5,6))
        self.assertEqual(GAMES, 10000)
        self.assertEqual(AUDIT, 12)
        for players in PLAYERS:
            self.assertEqual(exact_uniform_opening(players),
                             independent_polynomial(players))
        with self.assertRaises(ValueError):
            exact_uniform_opening(3)

    def test_uniform_card_identities_unequal_four(self):
        # The positions cannot be a uniform four-subset (exactly one position
        # per seat), but conditional on ANY selected position combination,
        # a uniform shuffle gives a uniform four-subset of original labeled
        # card IDENTITIES. A FOUR deal has 8,8,7,7 position counts.
        self.assertEqual([len(x) for x in deal(4,Random(9))],
                         [8,8,7,7])
        self.assertEqual(exact_uniform_opening(4)["future_rank_triple"],
                         Fraction(9*4, 4060))
        self.assertEqual(exact_uniform_opening(5)["future_rank_triple"],
                         Fraction(9*10, 4060))
        self.assertEqual(exact_uniform_opening(6)["future_rank_triple"],
                         Fraction(9*20, 4060) - Fraction(36,593775))

    def test_public_private_one_card_openings(self):
        for players in PLAYERS:
            champ=champion_standard(players)
            for j in range(5):
                seed=STARTS[players]-1000+j
                hands=deal(players,Random(seed))
                for label,pol,offset in (
                    ("champ",champ,10000000),
                    ("uniform",random_policy,20000000),
                ):
                    actions=private_first_round(hands,pol,seed+offset)
                    self.assertEqual(tuple(s for s,_ in actions),
                                     tuple(range(players)))
                    for seat,v in actions:
                        self.assertIn(v,hands[seat])
                    self.assertTrue(all(0<=x<=1 or k=="future_triples_count"
                                        for k,x in summarize_round(actions).items()))
                    _,hist=play(hands,pol,Random(seed+offset),
                                trace=True,cards_per_turn=1)
                    self.assertEqual(hist[0][1],actions,
                                     (players,seed,label))
                    before,moves,after=hist[0]
                    counted=Counter(v for _,v in moves)
                    t=before
                    while counted[t]==1:
                        t+=1
                    self.assertEqual(after,t)

    def test_small_original_cohort_and_restrictions(self):
        for players in PLAYERS:
            result=cohort(players,STARTS[players],8,audit=2)
            self.assertEqual(result["games"],8)
            self.assertFalse(result["full_game_victories_measured"])
            self.assertFalse(result["untouched_championship_holdouts_used"])
            with self.assertRaises(ValueError):
                cohort(players,STARTS[players]+1,1,audit=0)


if __name__=="__main__":
    unittest.main()
