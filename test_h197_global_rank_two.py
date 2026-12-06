"""H197 independent physical-engine and exact polynomial checks."""
import unittest
from collections import Counter
from random import Random

from game import deal,play
from final_round_reservation import independent_replay
from h193_pair_signal import worlds
from h197_global_rank_two import (
    CAP,DENOM,TARGET,index,coefficient_model,baseline_bits,
    direct_score,polynomial_score,build_problem,global_certificate)

class GlobalRankTwoTests(unittest.TestCase):
    def test_physical_worlds_and_polynomial_expansion(self):
        for n in (4,5,6):
            coeff,const,types=coefficient_model(n)
            self.assertEqual(types,len(worlds(n)))
            self.assertEqual(sum(w for _,_,w in worlds(n)),DENOM)
            self.assertEqual(direct_score(n,baseline_bits(n)),TARGET[n])
            self.assertEqual(polynomial_score(n,baseline_bits(n)),TARGET[n])
            random=Random(n*197)
            for _ in range(12):
                bits=tuple(random.randrange(2) for k in range(8*n))
                self.assertEqual(direct_score(n,bits),
                                 polynomial_score(n,bits,(coeff,const)))
            self.assertGreater(build_problem(n)["matrix"].shape[0],0)

    def test_original_one_card_source_and_unequal_hands(self):
        for n in (4,5,6):
            bits=baseline_bits(n)
            for seed in range(30):
                hands=deal(n,Random(197000+n*100+seed))
                self.assertEqual(tuple(map(len,hands)),CAP[n])
                self.assertEqual(Counter(x for h in hands for x in h),
                                 Counter({v:3 for v in range(1,11)}))
                def policy(hand,target,history,seat,rng):
                    c=hand.count(1);d=hand.count(2)
                    claim=(c==3 or (c in (1,2) and bits[index(seat,c,d)]))
                    return 1 if claim else min((x for x in hand if x!=1),default=1)
                win,trace=play(hands,policy,Random(seed+1000),
                               cards_per_turn=1,trace=True)
                self.assertEqual(independent_replay(hands,trace)>10,win)
                first=trace[0][1]
                observed=sum(value==1 for seat,value in first)
                expected=sum(int(h.count(1)==3 or
                                 (h.count(1) in (1,2) and bits[
                                     index(seat,h.count(1),h.count(2))]))
                             for seat,h in enumerate(hands))
                self.assertEqual(observed,expected)
                self.assertEqual(tuple(seat for seat,_ in first),
                                 tuple(range(n)))
                if n==4 and not win:
                    self.assertEqual(tuple(seat for seat,_ in trace[7][1]),
                                     (0,1))

    def test_all_seat_global_optimizer_against_independent_score(self):
        for n in (4,5,6):
            result=global_certificate(n,90)
            self.assertEqual(result["global_optimum_mass"],TARGET[n])
            self.assertEqual(result["baseline_mass"],TARGET[n])
            self.assertEqual(result["solver_relative_gap"],0.0)
            self.assertLess(result["solver_dual_upper_mass"],TARGET[n]+0.1)
            self.assertEqual(direct_score(n,result["optimal_bits"]),TARGET[n])

if __name__=="__main__":
    unittest.main()
