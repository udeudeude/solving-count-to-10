"""Independent H287 product-graph tests, original one-card replay and obstruction."""
from collections import Counter
from itertools import product
from random import Random
import unittest
from game import deal,play
from final_round_reservation import independent_replay
from h287_rainbow_calendar import SIZES,calendar,check_deal,first_rainbow

def concentrated(n):
    sizes=SIZES[n]
    first=[1,1,1,2,2,2]
    pool=[r for r in range(3,11) for _ in range(3)]
    first+=pool[:sizes[0]-6]
    pool=pool[sizes[0]-6:]
    rest=[]
    for size in sizes[1:]:
        rest.append(pool[:size]);pool=pool[size:]
    assert not pool
    return [first]+rest

class H287Skeptics(unittest.TestCase):
    def test_original_rules(self):
        for n,sizes in SIZES.items():
            for k in range(100):
                h=deal(n,Random(2026871500+n*100000+k))
                self.assertEqual(tuple(map(len,h)),sizes)
                self.assertEqual(check_deal(h),n)
    def test_exact_obstructions(self):
        for n in (4,5):
            h=concentrated(n)
            self.assertEqual(check_deal(h),n)
            self.assertIsNone(first_rainbow(h))
            self.assertIsNone(calendar(h))
            self.assertIsNotNone(calendar(h,force_two=False))
        for n in (4,5,6):
            h=deal(n,Random(2026878000+n));h[0][0]=11
            with self.assertRaises(ValueError):calendar(h)
    def test_every_distinct_anchor_pair(self):
        for n in (4,5,6):
            for k in range(350):
                h=deal(n,Random(2026873000+n*100000+k))
                for a in range(n):
                    for b in range(n):
                        if a!=b and 1 in h[a] and 2 in h[b]:
                            row=first_rainbow(h,(a,b))
                            self.assertEqual((row[a],row[b]),(1,2))
                            self.assertEqual(len(set(row)),n)
                            self.assertTrue(all(v in h[s] for s,v in enumerate(row)))
    def test_all_rounds_and_original_replay(self):
        for n in (4,5,6):
            for k in range(500):
                h=deal(n,Random(2026874000+n*100000+k))
                plan=calendar(h)
                if plan is None:
                    self.assertTrue(any(row.count(1)==3 and row.count(2)==3 for row in h))
                    continue
                self.assertEqual(tuple(map(len,plan)),SIZES[n])
                for seat,row in enumerate(plan):self.assertEqual(Counter(row),Counter(h[seat]))
                for t in range(max(SIZES[n])):
                    values=[row[t] for row in plan if t<len(row)]
                    self.assertEqual(len(set(values)),len(values))
                def oracle(hand,target,history,s,rng):return plan[s][len(history)]
                won,trace=play(h,oracle,Random(17),trace=True,cards_per_turn=1)
                self.assertGreaterEqual(trace[0][2],3)
                self.assertEqual(independent_replay(h,trace)>10,won)
                target=1
                residual=[Counter(row) for row in h]
                for before,moves,after in trace:
                    self.assertEqual(before,target)
                    c=Counter(v for _,v in moves)
                    self.assertTrue(all(v==1 for v in c.values()))
                    for s,v in moves:
                        self.assertGreater(residual[s][v],0);residual[s][v]-=1
                    while target in c and c[target]==1:target+=1
                    self.assertEqual(after,target)
                self.assertEqual(target>10,won)
    def test_independent_bruteforce_first_row(self):
        for n in (4,5,6):
            for k in range(30):
                h=deal(n,Random(2026875000+n*100000+k))
                possible=any(len(set(p))==n and p.count(1)==p.count(2)==1
                             for p in product(*(sorted(set(row)) for row in h)))
                self.assertEqual(first_rainbow(h) is not None,possible)
if __name__=="__main__":unittest.main()
