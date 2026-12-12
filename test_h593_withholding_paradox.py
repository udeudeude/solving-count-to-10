"""H593: independent physical STANDARD 4/5/6 'slower row wins' proof.

This fixture is OFFLINE: scripts are tailored to full original hands and do
NOT define a general privately legal after-dealing policy. No source H589
oracle imported; remaining physical actions are independently enumerated.
"""
import unittest
from collections import Counter
from itertools import product
from random import Random

from game import play
from final_round_reservation import independent_replay

WITNESSES = {
    4: {
        "prefix": ((1,2,5,6),(3,4,2,7),(5,3,6,9),
                   (6,4,7,10),(7,5,9,10)),
        "residual": ((8,10,1),(8,1,4),(8,2),(9,3)),
        "fast": (10,8,2,3), "slow": (8,8,2,3),
        "last_win": (10,1,8,9), "lengths": (8,8,7,7),
    },
    5: {
        "prefix": ((1,2,9,9,10),(3,4,1,2,10),
                   (5,6,7,7,3),(7,6,6,4,5)),
        "residual": ((8,10),(8,1),(8,2),(9,3),(4,5)),
        "fast": (10,8,2,3,4), "slow": (8,8,2,3,4),
        "last_win": (10,1,8,9,5), "lengths": (6,)*5,
    },
    6: {
        "prefix": ((1,2,3,6,7,9),(4,5,1,2,9,10),
                   (6,7,3,4,5,10)),
        "residual": ((8,10),(8,1),(8,2),(9,3),
                     (4,5),(6,7)),
        "fast": (10,8,2,3,4,6), "slow": (8,8,2,3,4,6),
        "last_win": (10,1,8,9,5,7), "lengths": (5,)*6,
    },
}


def initial_hands(data):
    n = len(data["residual"])
    return tuple(tuple(row[s] for row in data["prefix"]) + data["residual"][s]
                 for s in range(n))


def independent_count(rows):
    t = 1
    targets = []
    for row in rows:
        prior = t
        count = Counter(row)
        while t <= 10 and count[t] == 1:
            t += 1
        targets.append((prior, t))
        if t > 10:
            break
    return t, targets


def physical_after(original, rows):
    stock = [Counter(h) for h in original]
    for row in rows:
        for seat, rank in enumerate(row):
            assert stock[seat][rank] > 0, (seat,rank)
            stock[seat][rank] -= 1
    return tuple(tuple(stock[s].elements()) for s in range(len(original)))


class ScriptedOfflineRows:
    """Fixture of omniscient physical rows, NOT a deployable legal strategy."""
    def __init__(self, rows):
        self.rows = tuple(rows)

    def __call__(self, hand, target, history, seat, rng):
        rank = self.rows[len(history)][seat]
        assert rank in hand
        return rank


class H593WithholdingSkeptic(unittest.TestCase):
    def test_4_5_6_original_physical_paradox(self):
        for n, data in WITNESSES.items():
            with self.subTest(players=n):
                hands = initial_hands(data)
                self.assertEqual(tuple(map(len,hands)),data["lengths"])
                self.assertEqual(Counter(v for h in hands for v in h),
                                 Counter({v:3 for v in range(1,11)}))
                before = data["prefix"]
                faster = before + (data["fast"],)
                slower = before + (data["slow"],data["last_win"])
                self.assertEqual(data["fast"][1:], data["slow"][1:])
                self.assertEqual((data["fast"][0],data["slow"][0]),(10,8))
                tf, progress_f = independent_count(faster)
                ts, progress_s = independent_count(slower)
                self.assertEqual(progress_f[-1], (8,9))
                self.assertEqual(progress_s[-2:], [(8,8),(8,11)])
                self.assertEqual(ts,11)
                self.assertEqual(tf,9)
                won, hist = play(hands, ScriptedOfflineRows(slower),
                                 Random(42), cards_per_turn=1, trace=True)
                self.assertTrue(won)
                self.assertEqual(len(hist), {4:7,5:6,6:5}[n])
                self.assertEqual(independent_replay(hands, hist), 11)
                if n==4:
                    self.assertEqual(tuple(len(h) for h in
                                     physical_after(hands,slower)),(1,1,0,0))
                # Independent exhaustive ORIGINAL PHYSICAL final-row search
                # after the faster penultimate move. No rank-10 card remains.
                stock = physical_after(hands, faster)
                self.assertFalse(any(10 in hand for hand in stock))
                all_final = tuple(product(*(sorted(set(h)) for h in stock)))
                self.assertEqual(len(all_final), 4 if n==4 else 1)
                for last in all_final:
                    result, targets = independent_count(faster+(last,))
                    self.assertLessEqual(result,10,(n,last,targets))
                    lost, trace = play(hands,
                        ScriptedOfflineRows(faster+(last,)), Random(43),
                        cards_per_turn=1, trace=True)
                    self.assertFalse(lost)
                    self.assertEqual(independent_replay(hands,trace),result)
                print("H593_WITHHOLDING",n,
                      "fast_after",progress_f[-1][1],
                      "slow_after",progress_s[-2][1],
                      "winning_terminal",ts,
                      "all_fast_final_actions",len(all_final))


if __name__ == "__main__":
    unittest.main()
