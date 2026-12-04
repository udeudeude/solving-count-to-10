"""Independent legal-information, normalization and baseline tests."""
import unittest
from collections import Counter
from random import Random
from evolved_codebook import BookSix
from exact_belief import ExactPublicPosterior,prior_play_compatible
from exact_expectation import ExactExpectationDecision
from final_round_reservation import independent_replay
from game import deal,play
from joint_six import public_team_plan
from opening_aware_joint_six import OpeningAwareJointSix
from rebalanced_six import RebalancedSix

def histories(base):
    count=0
    for seed in range(101080000,101080400):
        hands=deal(6,Random(seed))
        _,trace=play(hands,base,trace=True,cards_per_turn=1)
        if len(trace)<4:continue
        h=trace[:3]
        used=Counter(v for _,moves,_ in h for _,v in moves)
        if any(used[v]==3 for v in range(h[-1][2],11)):continue
        yield hands,h
        count+=1
        if count==3:return

class OpeningAwareTests(unittest.TestCase):
    def test_original_book_exact_plan_unchanged(self):
        n=0
        for _,h in histories(BookSix()):
            self.assertEqual(public_team_plan(h),
                             public_team_plan(h,"fixed",BookSix()))
            n+=1
        self.assertEqual(n,3)

    def test_new_opening_conditional_physical_support(self):
        base=RebalancedSix()
        n=0
        for hands,h in histories(base):
            seats,maps,diag=public_team_plan(h,"fixed",base)
            self.assertEqual(len(seats),2)
            self.assertTrue(maps)
            initial,single,joint,mass,_=diag
            self.assertTrue(0< mass <=7484400)
            self.assertTrue(0<=initial<=single<=joint<=mass)
            for p in seats:
                own=list(hands[p])
                for _,moves,_ in h:own.remove(dict(moves)[p])
                pair=tuple(sorted(own))
                self.assertTrue(prior_play_compatible(base,pair,h,p))
                self.assertIn(pair,maps[p])
                self.assertIn(maps[p][pair],pair)
                self.assertGreater(ExactPublicPosterior(base,pair,h,p).total,0)
            n+=1
        self.assertEqual(n,3)

    def test_simultaneous_legal_single_card_replay_and_openings(self):
        base=RebalancedSix()
        joint=OpeningAwareJointSix(base)
        single=ExactExpectationDecision(base,"target")
        for seed in range(101081000,101081008):
            hands=deal(6,Random(seed))
            traces=[]
            for policy in (base,single,joint):
                won,h=play(hands,policy,Random(seed+10000000),
                           trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(hands,h)>10,won)
                self.assertTrue(all(len(moves)==6 for _,moves,_ in h))
                traces.append(h)
            self.assertEqual(traces[0][:3],traces[1][:3])
            self.assertEqual(traces[1][:3],traces[2][:3])

    def test_old_and_new_openings_actually_differ(self):
        changed=0
        for seed in range(101082000,101082030):
            hands=deal(6,Random(seed))
            _,a=play(hands,BookSix(),trace=True)
            _,b=play(hands,RebalancedSix(),trace=True)
            changed+=int(a[:3]!=b[:3])
        self.assertGreater(changed,0)

if __name__=="__main__":
    unittest.main()
