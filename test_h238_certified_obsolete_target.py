"""Independent theorem checks for H238's one-card real-win guarantee."""
import itertools
import unittest
from collections import Counter
from random import Random

from game import deal
from h237_terminal_predecessor import CUT, SIZES
from h238_certified_obsolete_target import (
    STARTS, COUNT, H238CertifiedExchange, certified_exchange, cohort)


def advance(target, cards):
    """Independent rank-count implementation, separate from game.play."""
    counts = Counter(cards)
    while target <= 10 and counts[target] == 1:
        target += 1
    return target


def last_two_outcome(target, residual, choices):
    if not all(c in hand for c,hand in zip(choices,residual)):
        raise AssertionError("unheld action")
    nxt = advance(target,choices)
    left = [list(h) for h in residual]
    for hand,choice in zip(left,choices):
        hand.remove(choice)
    if nxt > 10:
        return True
    final = [h[0] for h in left if h]
    return advance(nxt,final) > 10


class H238Skeptic(unittest.TestCase):
    def test_constructive_six_player_outsider_chain_rescue(self):
        residual = ((8,7),(9,1),(10,2),(3,4),(5,6),(7,7))
        self.assertEqual(tuple(map(len,residual)), (2,)*6)
        self.assertTrue(all(n<=3 for n in Counter(
            card for hand in residual for card in hand).values()))
        old = (7,9,10,3,5,7)
        new = (8,9,10,3,5,7)
        self.assertFalse(last_two_outcome(8,residual,old))
        self.assertTrue(last_two_outcome(8,residual,new))
        public = tuple((1, ((0,8),),1) for _ in range(CUT[6]-1)) + (
            (1,((1,2),),1),)
        self.assertEqual(certified_exchange(
            6,(8,7),8,public,0,7),8)

    def test_nonobsolete_swap_can_destroy_a_real_win(self):
        residual = ((9,10),(1,10),(2,),(3,))
        self.assertTrue(last_two_outcome(9,residual,(10,1,2,3)))
        self.assertFalse(last_two_outcome(9,residual,(9,1,2,3)))
        public = ((1,((0,9),),1),)*2 + ((1,((0,1),),1),)*4
        self.assertEqual(certified_exchange(
            4,(9,10),9,public,0,10),10)

    def test_necessary_guard_conditions_and_count_specific_rounds(self):
        for n in (4,5,6):
            self.assertEqual(sum(SIZES[n]),30)
            self.assertEqual(max(SIZES[n])-2,CUT[n])
            history = tuple((1,((0,8),),1) for _ in range(2)) + tuple(
                (1,((0,v),),1) for v in (2,3,4,5,6,7)[:CUT[n]-2])
            self.assertEqual(certified_exchange(n,(8,1),8,history,0,1),8)
            self.assertEqual(certified_exchange(n,(8,1),8,history[:-1],0,1),1)
            self.assertEqual(certified_exchange(n,(8,),8,history,0,8),8)
            self.assertEqual(certified_exchange(n,(8,8),8,history,0,8),8)
            self.assertEqual(certified_exchange(n,(8,9),8,history,0,9),9)
            self.assertEqual(certified_exchange(n,(9,1),8,history,0,1),1)
            with self.assertRaises(ValueError):
                certified_exchange(n,(8,1),8,history,0,3)

    def test_independent_random_physical_cut_exhaustive_other_seat_choices(self):
        # A separate, hand-agnostic exhaustive LAST TWO-round game evaluator.
        # For each random original deck, enumerate EVERY simultaneous choice
        # of every other actor in the penultimate round.
        checked = {4:0,5:0,6:0}
        for n in (4,5,6):
            rng = Random(173000000 + n)
            for _ in range(2000):
                hands = deal(n,rng)
                residual = tuple(tuple(h[-(2 if size>CUT[n]-0 else 1):])
                                  for h,size in zip(hands,SIZES[n]))
                # FOUR seats 2 and 3 have only one final card after
                # penultimate; all FIVE/SIX seats have two.
                residual = tuple(tuple(h[-(2 if n!=4 or s<2 else 1):])
                                 for s,h in enumerate(hands))
                for seat,hand in enumerate(residual):
                    if len(hand)!=2 or len(set(hand))!=2:continue
                    t,o=max(hand),min(hand)
                    if o>=t or t<2:continue
                    if sum(c==t for h in residual for c in h)!=1:continue
                    choices=[sorted(set(h)) if j!=seat else (o,)
                             for j,h in enumerate(residual)]
                    for joint in itertools.product(*choices):
                        newer=list(joint)
                        newer[seat]=t
                        before=last_two_outcome(t,residual,joint)
                        after=last_two_outcome(t,residual,tuple(newer))
                        if before and not after:
                            self.fail(("mathematical guarantee false",
                                       n,t,seat,residual,joint,newer))
                        checked[n]+=1
        self.assertTrue(all(k>=100 for k in checked.values()), checked)

    def test_real_frozen_cohort_two_seed_smoke(self):
        for n in (4,5,6):
            self.assertEqual(COUNT[n],400 if n==6 else 600)
            a,b=cohort(n,STARTS[n][0],2,audit=2)
            self.assertEqual(len(a),2)
            self.assertEqual(len(b),2)
            self.assertTrue(all(x>=y for x,y in zip(b,a)))


if __name__=="__main__":
    unittest.main()
