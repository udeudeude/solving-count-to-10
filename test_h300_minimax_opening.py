"""H300 independent original-slot and original-engine skeptical tests."""
import unittest
from itertools import combinations, product
from fractions import Fraction
from math import comb
from random import Random
from collections import Counter

from game import deal, play
from final_round_reservation import independent_replay
from h282_first_round_gap import no_communication_family
from h299_count_phase import score
from h300_minimax_opening import (
    SIZES, K, appointed_sets, choose_first_move, opening_claims,
    exact_robust, exact_uniform_deck, verify,
)


class H300Skeptic(unittest.TestCase):
    def test_new_minimax_exact_and_prior_upper_certificate(self):
        results = verify()
        expected = {4: Fraction(3, 4), 5: Fraction(3, 5), 6: Fraction(3, 5)}
        for n in (4, 5, 6):
            self.assertEqual(Fraction(results[n]["worst_deal_success"]), expected[n])
            self.assertEqual(Fraction(results[n]["upper_bound_from_indistinguishable_family"]),
                             expected[n])
            self.assertEqual(len(appointed_sets(n)), comb(n, K[n]))
            self.assertEqual(len(no_communication_family(n)), comb(n, 3))
            # Independently rescore EVERY deterministic bit-vector on H282's
            # full original legal indistinguishable-hand family.
            worlds = no_communication_family(n)
            best = max(sum(sum(bits[seat] for seat in holders) == 1
                           for holders, _hands in worlds)
                       for bits in product((0, 1), repeat=n))
            self.assertEqual(Fraction(best, len(worlds)), expected[n])
            for holders, hands in worlds:
                claims = [sum(choose_first_move(hands[s], s, owners) == 1
                              for s in range(n)) == 1
                          for owners in appointed_sets(n)]
                self.assertGreaterEqual(Fraction(sum(claims), len(claims)),
                                        expected[n])

    def test_independent_all_original_4060_slots_all_lotteries(self):
        # Direct 30-slot enumeration checks all possible rank-one locations,
        # including unequal FOUR hands; separate from weighted ownership code.
        for n in (4, 5, 6):
            roles = appointed_sets(n)
            successes = [0] * len(roles)
            collisions = [0] * len(roles)
            for slots in combinations(range(30), 3):
                holder = [sum(x % n == seat for x in slots) for seat in range(n)]
                self.assertEqual(sum(holder), 3)
                for ix, owners in enumerate(roles):
                    nclaims = sum(k >= 2 or (k == 1 and seat in owners)
                                  for seat, k in enumerate(holder))
                    successes[ix] += (nclaims == 1)
                    collisions[ix] += (nclaims > 1)
                    self.assertEqual(nclaims, opening_claims(holder, owners))
            mass = (Fraction(sum(successes), len(roles)),
                    Fraction(sum(collisions), len(roles)))
            self.assertEqual(mass, exact_uniform_deck(n))
            if n in (5, 6):
                self.assertEqual(max(successes), min(successes))
            # Original rank-one average-optimal count-only H299 comparator.
            s, d = {4: (1, 15), 5: (1, 31), 6: (1, 63)}[n]
            old_u, old_c, _silent = score(n, s, d)
            if n == 4:
                self.assertEqual(mass[0], Fraction(6181, 2))
                self.assertEqual(old_u - mass[0], Fraction(35, 2))
            else:
                self.assertEqual(mass[0], old_u)
            if n == 6:
                self.assertEqual((old_c, mass[1]), (250, 1000))

    def test_all_rank_one_ownership_types(self):
        for n, bound in ((4, Fraction(3, 4)),
                         (5, Fraction(3, 5)), (6, Fraction(3, 5))):
            _, _, grouped = exact_robust(n)
            self.assertEqual(set(grouped), {"(3,)", "(2, 1)", "(1, 1, 1)"})
            self.assertEqual(grouped["(3,)"], 1)
            self.assertEqual(min(grouped.values()), bound)

    def test_six_specific_failure_world_and_public_roles(self):
        # H282 gives a complete legal original deal with three separate ones.
        worlds = no_communication_family(6)
        hands = next(h for holders, h in worlds if holders == (0, 1, 2))
        def revealed(roles):
            return sum(choose_first_move(h, s, roles) == 1
                       for s, h in enumerate(hands))
        self.assertEqual(revealed((0, 1)), 2)  # public collision
        self.assertEqual(revealed((3, 4)), 0)  # public silence
        self.assertEqual(revealed((0, 3)), 1)  # successful count
        self.assertEqual(Counter(revealed(roles) for roles in appointed_sets(6)),
                         Counter({0: 3, 1: 9, 2: 3}))

    def test_actual_original_one_card_moves_and_independent_replay(self):
        for n in (4, 5, 6):
            roles = appointed_sets(n)
            for i in range(90):
                seed = 2300300000 + n * 10000 + i
                hands = deal(n, Random(seed))
                self.assertEqual(tuple(map(len, hands)), SIZES[n])
                appointed = roles[i % len(roles)]
                def policy(own, target, history, seat, rng):
                    return (choose_first_move(own, seat, appointed)
                            if not history else min(own))
                won, trace = play(hands, policy, Random(seed + 10000000),
                                  trace=True, cards_per_turn=1)
                expected = opening_claims(tuple(h.count(1) for h in hands),
                                          appointed)
                self.assertEqual(sum(v == 1 for _, v in trace[0][1]), expected)
                self.assertEqual(trace[0][2] > 1, expected == 1)
                self.assertEqual((independent_replay(hands, trace) > 10), won)
                self.assertEqual(tuple(seat for seat, _ in trace[0][1]),
                                 tuple(range(n)))
                self.assertEqual(Counter(x for h in hands for x in h),
                                 Counter({x: 3 for x in range(1, 11)}))


if __name__ == "__main__":
    unittest.main()
