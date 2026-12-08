"""Independent H270 target-collision, original-physical and posterior checks."""
import unittest
from itertools import product
from fractions import Fraction
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from exact_public_team_six import exact_public_team_plan_six
from h267_rotate_next_mutex import prior_trigger
from h270_certified_mutex_six import H270Coherent,certified_action,MODES
from h270_monopoly_census import uniform_slot_probabilities

class H270Skeptical(unittest.TestCase):
    def test_exact_uniform_slot_geometry(self):
        self.assertEqual(uniform_slot_probabilities(4,3),
                         (Fraction(8,45),Fraction(7,45)))
        self.assertEqual(uniform_slot_probabilities(5,0),
                         (Fraction(1,7),Fraction(4,35)))
        self.assertEqual(uniform_slot_probabilities(6,0),
                         (Fraction(2,17),Fraction(5,51)))

    def test_exhaustive_private_target_uniqueness(self):
        t=9
        for who in range(6):
            for a in range(6):
                for b in range(a,6):
                    hands=[[2,3,4] for _ in range(6)]
                    hands[a][0]=t
                    if a==b:hands[a][1]=t
                    else:hands[b][0]=t
                    for picks in product(range(3),repeat=6):
                        intentions=[hands[s][picks[s]] for s in range(6)]
                        for mode in MODES:
                            acts=[certified_action(h,intentions[s],s,who,t,mode)
                                  for s,h in enumerate(hands)]
                            self.assertTrue(all(v in h for v,h in zip(acts,hands)))
                            self.assertLessEqual(acts.count(t),1)
                            if mode=="force":
                                self.assertEqual(acts.count(t),int(
                                    t in hands[who] or
                                    any(h.count(t)==2 for h in hands)))
                            elif a==b and a!=who and intentions[a]==t:
                                self.assertEqual(acts.count(t),1)

    def test_complete_original_deals_and_true_pair_support(self):
        seen={m:0 for m in MODES};supported={m:0 for m in MODES}
        for k in range(35):
            seed=1904600000+k
            hands=deal(6,Random(seed))
            for mode in MODES:
                won,hist=play(hands,H270Coherent(mode),
                              Random(seed+10000000),cards_per_turn=1,trace=True)
                self.assertEqual((independent_replay(hands,hist)>10),won)
                self.assertTrue(all(
                    tuple(s for s,v in moves)==tuple(range(6))
                    for _,moves,_ in hist))
                if len(hist)<3 or not prior_trigger(6,hist[:3]):continue
                seen[mode]+=1
                tables,mass,diag=exact_public_team_plan_six(
                    tuple(hist[:3]),10000,2,"best","h270_"+mode,
                    "initial","portfolio")
                if not tables:continue
                rem=[list(h) for h in hands]
                for _,moves,_ in hist[:3]:
                    for seat,v in moves:rem[seat].remove(v)
                for seat,h in enumerate(rem):
                    self.assertIn(tuple(sorted(h)),tables[seat])
                supported[mode]+=1
        for mode in MODES:
            self.assertGreater(seen[mode],0)
            self.assertGreater(supported[mode],0)

if __name__=="__main__":
    unittest.main()
