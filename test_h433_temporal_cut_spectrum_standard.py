"""H433 independent brute-force temporal-cut and interval obstruction tests."""
import unittest
from collections import Counter
from itertools import product
from random import Random

from h433_temporal_cut_spectrum_standard import (
    cut_spectrum, singleton_cut_interval, two_row_cut_certificate,
    advance, BEFORE, ROUNDS, CUT,
)
from game import deal, play


def independent_winning_cuts(target, hands):
    # Independent direct two-round physical brute-force checker. No call
    # to cut_spectrum or its named functions.
    counts = set()
    for picks in product(*(range(len(h)) for h in hands)):
        first = [hands[s][picks[s]] for s in range(len(hands))]
        final = [hands[s][1 - picks[s]] for s in range(len(hands))]
        cur = target
        tally = Counter(first)
        while cur <= 10 and tally[cur] == 1:
            cur += 1
        if cur <= 10:
            tally = Counter(final)
            nxt = cur
            while nxt <= 10 and tally[nxt] == 1:
                nxt += 1
            if nxt <= 10:
                continue
        counts.add(cur - 1)
    return tuple(sorted(counts))


def reachable_two_round_fixture(players, compatible=False):
    # Publicly attributable ORIGINAL physical histories, 3 copies of 1..10.
    # Their target is 7 after three SIX or four FIVE complete rounds.
    if players == 5:
        rows = ((1, 2, 3, 4, 5), (6, 1, 2, 3, 4),
                (7, 7, 8, 8, 5), (9, 9, 10, 10, 6))
        rem = ((7, 9), (8, 10), (1, 2), (3, 4), (5, 6)) if compatible else (
            (7, 8), (9, 10), (1, 2), (3, 4), (5, 6))
    elif players == 6:
        rows = ((1, 2, 3, 4, 5, 6), (7, 7, 8, 8, 3, 4),
                (9, 9, 10, 10, 5, 6))
        rem = ((7, 9), (8, 10), (1, 2), (3, 4), (5, 6), (1, 2)) if compatible else (
            (7, 8), (9, 10), (1, 2), (3, 4), (5, 6), (1, 2))
    else:
        raise ValueError('five or six only')
    original = [tuple(row[s] for row in rows) + rem[s] for s in range(players)]
    # Swapping the two required private pairs changes no GLOBAL counts.
    assert Counter(v for hand in original for v in hand) == Counter({v: 3 for v in range(1, 11)})
    assert all(len(h) == (6 if players == 5 else 5) for h in original)
    current = 1
    for row in rows:
        current = advance(current, row)
    assert current == 7
    return original, rows, rem


class H433Test(unittest.TestCase):
    def test_exact_public_original_witnesses(self):
        for players in (5, 6):
            for compatible in (False, True):
                full, rows, residual = reachable_two_round_fixture(players, compatible)
                self.assertEqual(tuple(map(len, residual)), BEFORE[players])
                self.assertEqual(singleton_cut_interval(7, residual), (8,) if compatible else ())
                self.assertEqual(cut_spectrum(players, 7, residual)['winning_cuts'], (8,) if compatible else ())
                self.assertEqual(independent_winning_cuts(7, residual), (8,) if compatible else ())
                # Reconstruct original-game prefix via legal self-contained prearranged chart.
                class Fixed:
                    def __call__(self, hand, target, history, seat, rng):
                        return rows[len(history)][seat] if len(history) < len(rows) else min(hand)
                _win, trace = play(full, Fixed(), Random(1), trace=True, cards_per_turn=1)
                self.assertEqual(len(trace), ROUNDS[players])
                self.assertEqual(tuple(h[2] for h in trace[:len(rows)])[-1], 7)

    def test_all_cut_profiles_independent_2_to_6(self):
        # Exhaustive parity and singleton fixtures including duplicate hands.
        for players in (5, 6):
            for k in range(2, 7):
                for z in range(20):
                    hands = tuple((1 + (i * 5 + z) % 10,
                                   1 + (i * 3 + z + k) % 10)
                                  for i in range(players))
                    target = k
                    # Reject synthetic impossible >3-rank state; no false
                    # claims about likelihood or reachable physical worlds.
                    if max(Counter(v for h in hands for v in h).values()) > 3:
                        continue
                    spec = cut_spectrum(players, target, hands)
                    self.assertEqual(spec['winning_cuts'],
                                     independent_winning_cuts(target, hands))
                    interval = singleton_cut_interval(target, hands)
                    if interval is not None:
                        self.assertEqual(interval, spec['winning_cuts'])

    def test_cut_certificate_exact_converse(self):
        for first in product((7, 8, 9), repeat=3):
            for last in product((7, 8, 9, 10), repeat=3):
                winner = advance(advance(7, first), last) > 10
                self.assertEqual(bool(two_row_cut_certificate(7, first, last)), winner)

    def test_four_no_ghost_eighth_round(self):
        # TWO remaining long-hand cards after sixth; exactly one final row.
        target = 9
        hands = ((9, 10, 8), (9, 10, 8), (1, 2), (3, 4))
        self.assertEqual(tuple(map(len, hands)), BEFORE[4])
        spec = cut_spectrum(4, target, hands)
        self.assertTrue(spec['winning_joint_schedules'] >= 0)
        for bad in ((2, 2, 2, 2), (3, 3, 1, 1)):
            with self.assertRaises(ValueError):
                cut_spectrum(4, target, ((1,) * bad[0], (2,) * bad[1],
                                         (3,) * bad[2], (4,) * bad[3]))

    def test_actual_original_deal_geometry(self):
        for players in (4, 5, 6):
            for seed in range(8):
                original = deal(players, Random(seed+20406370000))
                self.assertEqual(tuple(map(len, original)),
                                 (8,8,7,7) if players == 4 else (30//players,)*players)
                remain = [h[CUT[players]:] for h in original]
                self.assertEqual(tuple(map(len, remain)), BEFORE[players])
                cut_spectrum(players, 5, remain)


if __name__ == '__main__':
    unittest.main()
