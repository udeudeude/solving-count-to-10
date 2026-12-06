"""H166: fully reachable FOUR/FIVE/SIX two-seat AND-gate witness checks.

Every test uses the original one-card physical engine, legal initial hands,
public attributable plays, and a precommitted own-hand-only policy.
These are constructive examples, not H126/H154/H156 reachable-policy claims.
"""
import unittest
from collections import Counter
from game import play
from final_round_reservation import independent_replay

CASES = {
    4: {
        "prefix": ((6,2,3,1), (5,10,7,8), (9,2,5,1),
                   (9,7,4,3), (1,10,5,8), (6,7,2,4)),
        "residual": ((9,10), (6,8), (3,), (4,)),
        "fourth": (10,6,3,4),
        "switches": ((0,9),(1,8)),
        "target": 8,
    },
    5: {
        "prefix": ((9,6,4,6,1), (10,8,7,8,3),
                   (3,2,1,7,5), (5,6,4,9,2)),
        "residual": ((1,2), (8,10), (7,9), (3,4), (5,10)),
        "fourth": (2,8,9,4,5),
        "switches": ((1,10),(2,7)),
        "target": 7,
    },
    6: {
        "prefix": ((4,5,2,3,1,8), (1,8,10,3,10,6),
                   (7,1,9,7,5,5)),
        "residual": ((9,9), (4,10), (3,6), (6,7), (2,8), (2,4)),
        "fourth": (9,10,6,6,8,2),
        "switches": ((1,4),(4,2)),
        "target": 7,
    },
}


def full_deal(case):
    n=len(case["residual"])
    return tuple(tuple(round_[seat] for round_ in case["prefix"]) +
                 tuple(case["residual"][seat]) for seat in range(n))


def precommitted_policy(case, switched_seats):
    """No other player hand, private messages, or hidden state in decisions."""
    prescribed = dict(case["switches"])
    def policy(hand, target, history, player, rng):
        time = len(history)
        if time < len(case["prefix"]):
            return case["prefix"][time][player]
        if time == len(case["prefix"]):
            if player in switched_seats:
                return prescribed[player]
            return case["fourth"][player]
        if len(hand) != 1:
            raise AssertionError("remaining card must be forced")
        return hand[0]
    return policy


class H166OriginalGameConstruction(unittest.TestCase):
    def test_strict_two_seat_complementarity_all_standard_counts(self):
        for n, case in CASES.items():
            with self.subTest(players=n):
                hands=full_deal(case)
                self.assertEqual(Counter(x for h in hands for x in h),
                                 Counter({rank:3 for rank in range(1,11)}))
                expected={4:(8,8,7,7),5:(6,)*5,6:(5,)*6}[n]
                self.assertEqual(tuple(map(len,hands)),expected)
                a,b=(seat for seat,_ in case["switches"])
                outcomes={}
                for switched in ((),(a,),(b,),(a,b)):
                    won,history=play(
                        hands,precommitted_policy(case,frozenset(switched)),
                        trace=True,cards_per_turn=1)
                    self.assertEqual(len(history),len(case["prefix"])+2)
                    self.assertEqual(history[len(case["prefix"])-1][2],
                                     case["target"])
                    self.assertEqual(history[len(case["prefix"])][0],
                                     case["target"])
                    self.assertEqual((independent_replay(hands,history)>10),
                                     won)
                    self.assertTrue(all(
                        tuple(player for player,_ in moves)==tuple(
                            p for p,h in enumerate(hands) if len(h)>round_no)
                        for round_no,(_,moves,_) in enumerate(history)))
                    outcomes[switched]=won
                self.assertEqual(outcomes,{():False,(a,):False,
                                           (b,):False,(a,b):True})


if __name__ == "__main__":
    unittest.main()
