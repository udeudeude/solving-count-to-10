"""Independent exhaustive finite checks of H496 counted-certificate theorem.

This is deliberately a tiny physical-row interpreter, independent of game.play
and H492's selector. Some abstract rows permit more duplicates than the
physical 30-card deck, making these finite checks strictly more demanding.
"""
import itertools
import unittest
from collections import Counter


def advance(target, cards):
    counts = Counter(cards)
    while counts[target] == 1:
        target += 1
    return target


def two_rows_win(start, first, second, max_rank=5):
    after = advance(start, first)
    return after > max_rank or advance(after, second) > max_rank


class H496ProofChecks(unittest.TestCase):
    def test_one_injection_abstract_exact_exhaustion(self):
        total, counted, burned, premature_regressions = 0, 0, 0, 0
        for target in range(2,5):
            for future in range(target,6):
                allowed = [x for x in range(1,6) if x != future]
                for obsolete in range(1,target):
                    for a,b,c,d in itertools.product(allowed, repeat=4):
                        # Seat zero chooses obsolete or unique surviving future
                        # in the penultimate row; the next row is compulsory.
                        base_first = (obsolete,a,c)
                        changed_first = (future,a,c)
                        base_last = (future,b,d)
                        changed_last = (obsolete,b,d)
                        base = two_rows_win(target,base_first,base_last)
                        changed = two_rows_win(target,changed_first,changed_last)
                        reached = advance(target,changed_first)
                        total += 1
                        if reached > future:
                            counted += 1
                            self.assertFalse(base and not changed, (
                                target,future,obsolete,a,b,c,d))
                        else:
                            burned += 1
                            self.assertFalse(changed, (
                                target,future,obsolete,a,b,c,d))
                            premature_regressions += int(base and not changed)
        self.assertGreater(total,3000)
        self.assertGreater(counted,0)
        self.assertGreater(burned,0)
        self.assertGreater(premature_regressions,0)
        print("H496_EXACT_ONE", total,counted,burned,premature_regressions,
              flush=True)

    def test_two_simultaneous_certified_injections(self):
        total = 0
        for target in (2,3):
            for a,b in itertools.permutations(range(target,6),2):
                allowed=[x for x in range(1,6) if x not in (a,b)]
                for old1,old2 in itertools.product(range(1,target),repeat=2):
                    for other_response,other_final in itertools.product(
                            allowed,repeat=2):
                        baseline_first=(old1,old2,other_response)
                        changed_first=(a,b,other_response)
                        baseline_final=(a,b,other_final)
                        changed_final=(old1,old2,other_final)
                        base=two_rows_win(target,baseline_first,baseline_final)
                        changed=two_rows_win(target,changed_first,changed_final)
                        reached=advance(target,changed_first)
                        total+=1
                        if reached>max(a,b):
                            self.assertFalse(base and not changed)
                        else:
                            self.assertFalse(changed)
        self.assertGreater(total,50)
        print("H496_EXACT_TWO",total,flush=True)

    def test_four_seven_round_final_only(self):
        total=0
        for target in range(2,5):
            for future in range(target,6):
                allowed=[x for x in range(1,6) if x != future]
                for old in range(1,target):
                    for three_other_seats in itertools.product(allowed,repeat=3):
                        base=advance(target,(old,)+three_other_seats)
                        changed=advance(target,(future,)+three_other_seats)
                        self.assertGreaterEqual(changed,base)
                        total+=1
        self.assertGreater(total,100)

    def test_concrete_failure_when_future_burned(self):
        # Two prior rank-4 copies are already publicly spent.
        self.assertTrue(two_rows_win(2,(1,2,5),(4,3,5)))
        self.assertFalse(two_rows_win(2,(4,2,5),(1,3,5)))
        self.assertEqual(advance(2,(4,2,5)),3)


if __name__=="__main__":
    unittest.main()
