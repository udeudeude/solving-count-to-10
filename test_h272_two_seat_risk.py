"""Independent H272 arithmetic, physical and original-posterior skeptics."""
import unittest
from itertools import combinations,product
from fractions import Fraction
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h272_two_seat_risk_geometry import CAPS,geometry,nondominated
from h272_two_seat_certified import (H272Coherent,H272Opening,mutex_action,
                                     privileged,prior_trigger,trigger,CUT,SIZES)
from exact_public_team_six import exact_public_team_plan_six

class H272Skeptical(unittest.TestCase):
    def test_all_owner_subsets_both_certificate_modes(self):
        for p in CAPS:
            for k in range(1,p+1):
                for chosen in combinations(range(p),k):
                    for certificate in (False,True):
                        g=geometry(p,chosen,certificate)
                        self.assertEqual(sum(g["counts"].values()),g["total"])
    def test_exact_pareto_safety_liveness(self):
        self.assertEqual((geometry(4,(0,2))["unique"],geometry(4,(0,2))["collision"]),
                         (Fraction(33,45),Fraction(2,15)))
        self.assertEqual((geometry(5,(0,1))["unique"],geometry(5,(0,1))["collision"]),
                         (Fraction(23,35),Fraction(3,35)))
        self.assertEqual((geometry(6,(0,1))["unique"],geometry(6,(0,1))["collision"]),
                         (Fraction(10,17),Fraction(1,17)))
        for p in (5,6):
            two=geometry(p,(0,1),True)
            three=geometry(p,(0,1,2),False)
            self.assertGreaterEqual(two["unique"],three["unique"])
            self.assertLess(two["collision"],three["collision"])
            self.assertTrue(any(len(x["authorized"])==2 for x in nondominated(p)))
    def test_any_private_intention_same_two_target_distribution(self):
        for p in (5,6):
            for a in range(p):
                for b in range(a,p):
                    hands=[[2,3,4] for _ in range(p)]
                    hands[a][0]=9
                    if a==b:hands[a][1]=9
                    else:hands[b][0]=9
                    for elected in combinations(range(p),2):
                        # Actual intended cards may be target or non-target,
                        # but forced dual-certified claim count must be invariant.
                        expect=sum((9 in hands[s]) if s in elected
                                   else (hands[s].count(9)==2)
                                   for s in range(p))
                        for xs in product((0,1,2),repeat=p):
                            actions=[mutex_action(h,h[xs[s]],s,elected,9)
                                     for s,h in enumerate(hands)]
                            self.assertTrue(all(a in h for a,h in zip(actions,hands)))
                            self.assertEqual(actions.count(9),expect)
    def test_five_six_original_deal_and_posterior_support(self):
        for p in (5,6):
            matched=0
            for k in range(32):
                seed=1925600000+p*100+k
                hands=deal(p,Random(seed))
                self.assertEqual(tuple(map(len,hands)),SIZES[p])
                old,ctl=play(hands,champion_standard(p),
                              Random(seed+10000000),cards_per_turn=1,trace=True)
                won,hist=play(hands,H272Coherent(p,"dual_certified"),
                              Random(seed+10000000),cards_per_turn=1,trace=True)
                self.assertEqual((independent_replay(hands,ctl)>10),old)
                self.assertEqual((independent_replay(hands,hist)>10),won)
                self.assertEqual(ctl[:CUT[p]],hist[:CUT[p]])
                self.assertTrue(all(tuple(s for s,_ in moves)==tuple(range(p))
                                    for _,moves,_ in hist))
                if len(hist)<=CUT[p]+1 or not prior_trigger(p,hist[:CUT[p]+1]):
                    continue
                matched+=1
                public=tuple(hist[:CUT[p]+1])
                if p==5:
                    from h272_two_seat_certified import h272_five_plan
                    tables,mass,diag=h272_five_plan(public,"dual_certified")
                else:
                    tables,mass,diag=exact_public_team_plan_six(
                        public,10000,2,"best","h272_dual_certified","initial","portfolio")
                if not tables:continue
                remain=[list(h) for h in hands]
                for _,moves,_ in public:
                    for seat,v in moves:remain[seat].remove(v)
                for s in range(p):
                    self.assertIn(tuple(sorted(remain[s])),tables[s])
            self.assertGreater(matched,0)

if __name__=="__main__":unittest.main()
