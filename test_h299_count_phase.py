"""H299 independent original 4060-slot checks and one-card game physical replay."""
import unittest
from math import comb
from random import Random
from itertools import combinations
from fractions import Fraction
from game import deal,play
from final_round_reservation import independent_replay
from h299_count_phase import (SIZES,DEN,score,weighted_allocations,score_types,
                              optimum,envelope,verify)

def independent_slots(n,singletons,doubles):
    outcomes=[0,0,0]
    for locations in combinations(range(30),3):
        copies=[sum(slot%n==seat for slot in locations) for seat in range(n)]
        claims=sum(bool(k) and (k==3 or (k==1 and singletons>>s&1)
                      or (k==2 and doubles>>s&1))
                   for s,k in enumerate(copies))
        outcomes[min(claims,2)]+=1
    return outcomes[1],outcomes[2],outcomes[0]

class H299Skeptic(unittest.TestCase):
    def test_exact_full_penalty_envelope(self):
        out=verify()
        self.assertEqual(sum(p["policies"] for p in out.values()),5376)
        self.assertEqual([len(weighted_allocations(n)) for n in SIZES],
                         [20,35,56])
        self.assertEqual([len(score_types(n)) for n in SIZES],[100,54,78])
        self.assertEqual(optimum(4,Fraction(3,4))[0],2688)
        self.assertEqual(optimum(4,Fraction(7,8))[0],2646)
        self.assertEqual(optimum(5,Fraction(2))[0],2116)
        self.assertEqual(optimum(6,Fraction(3))[0],1810)

    def test_independent_physical_original_slot_checks(self):
        # All envelope winners plus 20 fixed random mask pairs per count.
        for n in SIZES:
            rng=Random(2299000+n)
            checks={mask for _,_,_,mask in envelope()[n]}
            checks.update((rng.randrange(1<<n),rng.randrange(1<<n))
                          for _ in range(20))
            for m1,m2 in checks:
                self.assertEqual(score(n,m1,m2),
                                 independent_slots(n,m1,m2))
                self.assertEqual(sum(score(n,m1,m2)),DEN)

    def test_original_one_card_physical_replays(self):
        for n in SIZES:
            for index,(_lam,_u,_c,(m1,m2)) in enumerate(envelope()[n]):
                for j in range(60):
                    seed=2299000000+10000*n+100*index+j
                    physical=deal(n,Random(seed))
                    self.assertEqual(tuple(map(len,physical)),SIZES[n])
                    def policy(hand,target,history,seat,rng):
                        k=hand.count(1)
                        if target==1 and k and (k==3 or
                          (k==1 and m1>>seat&1) or (k==2 and m2>>seat&1)):
                            return 1
                        return max(v for v in hand if v!=1) if any(v!=1 for v in hand) else 1
                    won,trace=play(physical,policy,Random(seed+10000000),
                                   trace=True,cards_per_turn=1)
                    expected=sum(1 for s,h in enumerate(physical)
                                 if h.count(1)==3 or
                                 (h.count(1)==1 and m1>>s&1) or
                                 (h.count(1)==2 and m2>>s&1))
                    self.assertEqual(sum(v==1 for _,v in trace[0][1]),expected)
                    self.assertEqual((independent_replay(physical,trace)>10),won)

if __name__=="__main__":unittest.main()
