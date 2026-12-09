"""Independent skeptical H303 oracle checks, original one-card game and FOUR imbalance."""
import unittest
from collections import Counter
from itertools import product
from random import Random

from game import deal, play, lowest_useful
from final_round_reservation import independent_replay
from h303_terminal_oracle_gap import (
    CUT, STARTS, audit_game, count_forward, oracle_suffix, remaining_after,
)


def independent_two_turn_test(target, hands):
    """Second enumerator using explicit Counter differences, unlike H303."""
    active = [i for i, hand in enumerate(hands) if hand]
    counts = (0, 0)
    successful = 0
    total = 0
    for first in product(*[sorted(set(hands[i])) for i in active]):
        total += 1
        r = [list(h) for h in hands]
        for i, v in zip(active, first):
            r[i].remove(v)
        tally = Counter(first)
        nxt = target
        while nxt <= 10 and tally[nxt] == 1:
            nxt += 1
        if nxt <= 10:
            final = Counter(h[0] for h in r if h)
            while nxt <= 10 and final[nxt] == 1:
                nxt += 1
        successful += int(nxt > 10)
    return successful, total


class H303OracleSkeptic(unittest.TestCase):
    def test_simple_exact_cases_and_independent_second_enumerator(self):
        cases = [
            (9, ((9,10),(9,10)), 2, 4),
            (10, ((10,10),(8,9)), 2, 2),
            (9, ((9,9),(8,8)), 0, 1),
            (10, ((10,10),(3,4),(3,),(7,)), 2, 2),
            (9, ((1,1),(9,10),(9,),(10,)), 0, 2),
        ]
        for target, hands, expected, total in cases:
            n, possibilities, first, suffix = oracle_suffix(target, hands)
            self.assertEqual((n, possibilities), (expected, total))
            self.assertEqual((n, possibilities),
                             independent_two_turn_test(target, hands))
            self.assertEqual(bool(first), n>0)

    def test_frozen_cohorts_and_original_standard_sizes(self):
        self.assertEqual(CUT, {4:6,5:4,6:3})
        self.assertEqual(tuple(STARTS), (4,5,6))
        for n, expected in ((4,(8,8,7,7)),(5,(6,)*5),(6,(5,)*6)):
            for seed in range(20263000,20263008):
                physical=deal(n,Random(seed))
                self.assertEqual(tuple(map(len, physical)), expected)
                self.assertEqual(Counter(v for h in physical for v in h),
                                 Counter({v:3 for v in range(1,11)}))
                won, trace=play(physical,lowest_useful,Random(0),
                                cards_per_turn=1,trace=True)
                info=audit_game(physical,won,trace,n,True)
                self.assertGreaterEqual(int(info["possible"]),int(won))
                if len(trace)>=CUT[n]:
                    rem=remaining_after(physical,trace[:CUT[n]])
                    self.assertEqual(tuple(map(len,rem)),
                                     {4:(2,2,1,1),5:(2,)*5,6:(2,)*6}[n])
                    target=trace[CUT[n]-1][2]
                    if target > 10:
                        self.assertTrue(won)
                        continue
                    expected_scores=independent_two_turn_test(target,rem)
                    nwin, nchoices, _, _=oracle_suffix(target,rem)
                    self.assertEqual((nwin,nchoices),expected_scores)

    def test_completed_engine_trace_still_uses_public_attributable_cards(self):
        for n in (4,5,6):
            hands=deal(n,Random(20333000+n))
            w,trace=play(hands,lowest_useful,Random(0),True,1)
            self.assertEqual((independent_replay(hands,trace)>10),w)
            for i,(_before,moves,_after) in enumerate(trace):
                self.assertEqual(tuple(seat for seat,_ in moves),
                                 tuple(s for s,h in enumerate(hands)
                                       if len(h)>i))
                self.assertEqual(len(moves),sum(len(h)>i for h in hands))

    def test_invalid_hands_rejected(self):
        with self.assertRaises(ValueError):
            oracle_suffix(3,((1,2,3),(4,5)))
        with self.assertRaises(ValueError):
            oracle_suffix(3,())

if __name__ == "__main__":
    unittest.main()
