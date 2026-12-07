"""Skeptical H239 original-engine and independent theorem checks."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h237_terminal_predecessor import CUT, SIZES
from h238_certified_obsolete_target import certified_exchange
from h239_certified_dual_monopoly import (
    STARTS, COUNT, H239CertifiedDualMonopoly, certified_choice, cohort)
from h239_independent_dual_cut_audit import (
    audit, final_two_outcome, negative_control)


def public_history(players, target=8, future=10, future_spent=2):
    """Two legal physical copies spent in prior moves, with seat attribution.

    This mock is for certificate truth tables only; it does not purport to
    be the public trace of a reachable game at its advertised target.
    """
    pool = [v for v in range(1, 11) if v not in (target, future)
            for _ in range(3)]
    moves = []
    for round_no in range(CUT[players]):
        joint = []
        for seat in range(players):
            if seat == 0 and round_no in (0, 1):
                card = target
            elif seat == 1 and round_no < future_spent:
                card = future
            else:
                card = pool.pop(0)
            joint.append((seat, card))
        moves.append((1, tuple(joint), 1))
    return tuple(moves)


class H239Skeptic(unittest.TestCase):
    def test_frozen_count_rules_and_card_multiplicity(self):
        for n in (4, 5, 6):
            self.assertEqual(sum(SIZES[n]), 30)
            self.assertEqual(max(SIZES[n]) - 2, CUT[n])
            self.assertEqual(COUNT[n], 250 if n == 6 else 350)
            hand = deal(n, Random(23999 + n))
            self.assertEqual(tuple(map(len, hand)), SIZES[n])
            self.assertEqual(Counter(x for h in hand for x in h),
                             Counter({x: 3 for x in range(1, 11)}))

    def test_certificate_only_uses_own_hand_and_attributed_public(self):
        for n in (4, 5, 6):
            public = public_history(n)
            self.assertEqual(certified_choice(n, (8, 10), 8, public, 2, 10), 8)
            self.assertEqual(certified_choice(n, (8, 2), 8, public, 2, 2), 8)
            self.assertEqual(certified_choice(n, (8, 10), 8,
                public_history(n, future_spent=1), 2, 10), 10)
            self.assertEqual(certified_choice(n, (8, 10), 8,
                public[:-1], 2, 10), 10)
            self.assertEqual(certified_choice(n, (8, 8), 8, public, 2, 8), 8)
            self.assertEqual(certified_choice(n, (8,), 8, public, 2, 8), 8)
            self.assertEqual(certified_choice(n, (8, 10), 8, public, 2, 8), 8)
            with self.assertRaises(ValueError):
                certified_choice(n, (8, 10), 8, public, 2, 9)

    def test_reduces_to_h238_on_obsolete_alternative(self):
        for n in (4, 5, 6):
            public = public_history(n)
            self.assertEqual(certified_choice(n, (8, 2), 8, public, 2, 2),
                             certified_exchange(n, (8, 2), 8, public, 2, 2))
            # An unsafe higher card must NOT pass the new certificate.
            self.assertEqual(certified_choice(n, (8, 10), 8,
                public_history(n, future_spent=1), 2, 10), 10)

    def test_independent_synthetic_strict_rescue_and_negative_control(self):
        cut = ((9, 10), (2, 3), (2,), (4,))
        self.assertFalse(final_two_outcome(9, cut, (10, 2, 2, 4)))
        self.assertTrue(final_two_outcome(9, cut, (9, 2, 2, 4)))
        negative_control()
        self.assertEqual(audit(4, 30)[3], 0)
        self.assertEqual(audit(5, 30)[3], 0)
        self.assertEqual(audit(6, 30)[3], 0)

    def test_champion_real_deals_private_and_nonregression_smoke(self):
        for n in (4, 5, 6):
            ref = champion_standard(n)
            alternative = H239CertifiedDualMonopoly(n, ref)
            for k in range(2):
                seed = 1720000000 + 100*n + k
                cards = deal(n, Random(seed))
                old, trace_old = play(cards, ref, Random(seed + 10000000),
                                      cards_per_turn=1, trace=True)
                new, trace_new = play(cards, alternative,
                                      Random(seed + 10000000),
                                      cards_per_turn=1, trace=True)
                self.assertFalse(old and not new)
                self.assertEqual(trace_old[:CUT[n]], trace_new[:CUT[n]])
                self.assertEqual(independent_replay(cards, trace_new) > 10, new)

    def test_registered_paired_two_seed_smoke(self):
        for n in (4, 5, 6):
            result = cohort(n, STARTS[n][0], 2, audit=2)
            self.assertEqual(tuple(result),
                             ("champion", "h238_obsolete", "h239_dual"))
            self.assertTrue(all(len(v) == 2 for v in result.values()))


if __name__ == "__main__":
    unittest.main()
