"""Tests for legal three-seat endgame improvement without opponent-hand access."""
import unittest
from random import Random
from collections import Counter

from game import deal, play
from five_exact import five_champion, five_scores
from joint_five import JointFive, public_team_plan
from third_five import third_seat, third_scores, ThirdFive
from final_round_reservation import independent_replay


class ThirdFiveTests(unittest.TestCase):
    def trace_before_fifth(self, seed):
        base=five_champion()
        hands=deal(5,Random(seed))
        _win, hist=play(hands,base,trace=True)
        if len(hist) < 4 or hist[3][2] > 10:
            return None
        state=[list(h) for h in hands]
        for _,moves,_ in hist[:4]:
            for p,v in moves: state[p].remove(v)
        return hands,tuple(hist[:4]),state

    def test_designated_seats_distinct(self):
        for target in range(1,11):
            from joint_five import designated_seats
            a,b=designated_seats(target,"target")
            c=third_seat(target)
            self.assertEqual(len({a,b,c}),3)
            self.assertEqual(c,(b+1)%5)

    def test_untreated_posterior_exactly_matches_independent_solver(self):
        base=five_champion()
        checked=0
        for seed in range(67200000,67200160):
            fixture=self.trace_before_fifth(seed)
            if fixture is None: continue
            _,hist,left=fixture
            target=hist[-1][2]
            p=third_seat(target)
            hand=tuple(left[p])
            if hand[0]==hand[1]:continue
            # The two implementations use different recursion/data structures.
            self.assertEqual(third_scores(base,hand,target,hist,p,
                                          use_pair=False),
                             five_scores(base,hand,target,hist,p),seed)
            checked+=1
            if checked>=8:break
        self.assertGreaterEqual(checked,8)

    def test_private_third_seat_never_worsens_conditional_expectation(self):
        base=five_champion()
        chosen=0
        for seed in range(67201000,67201200):
            fixture=self.trace_before_fifth(seed)
            if fixture is None: continue
            _,hist,left=fixture
            target=hist[-1][2];p=third_seat(target)
            hand=tuple(left[p])
            if hand[0]==hand[1]:continue
            played=Counter(v for _,moves,_ in hist for _,v in moves)
            if any(played[v]==3 for v in range(target,11)):continue
            old=JointFive(base)(hand,target,hist,p,Random(0))
            new=ThirdFive(base)(hand,target,hist,p,Random(73))
            w0,w1,total=third_scores(base,hand,target,hist,p)
            self.assertTrue(0<total<=2520)
            expected={hand[0]:w0,hand[1]:w1}
            self.assertGreaterEqual(expected[new],expected[old],seed)
            chosen+=1
            if chosen>=7:break
        self.assertGreaterEqual(chosen,7)

    def test_engine_rules_public_history_and_determinism(self):
        base=five_champion()
        strategy=ThirdFive(base)
        for seed in range(67203000,67203025):
            hands=deal(5,Random(seed))
            won,hist=play(hands,strategy,trace=True,cards_per_turn=1)
            self.assertEqual(independent_replay(hands,hist)>10,won)
            self.assertEqual((won,hist),
                             play(hands,strategy,trace=True,cards_per_turn=1))
            for before,moves,after in hist:
                self.assertEqual(len(moves),5)
                self.assertEqual(set(p for p,_ in moves),set(range(5)))

    def test_first_four_rounds_identical_to_frozen_pair_champion(self):
        base=five_champion()
        old=JointFive(base)
        new=ThirdFive(base)
        for seed in range(67204000,67204020):
            hands=deal(5,Random(seed))
            _,a=play(hands,old,trace=True)
            _,b=play(hands,new,trace=True)
            self.assertEqual(a[:4],b[:4])

if __name__=="__main__":
    unittest.main()
