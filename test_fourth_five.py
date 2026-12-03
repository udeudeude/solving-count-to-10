"""Verification for exact fourth five-player teammate, including independent controls."""
from collections import Counter
from random import Random
import unittest

from exact_belief import prior_play_compatible
from final_round_reservation import independent_replay
from five_exact import five_champion, five_scores
from fourth_five import FourthFive, fourth_scores, fourth_seat, public_third_table
from game import deal,play
from joint_five import designated_seats
from third_five import ThirdFive, third_seat


def observation(hands,prefix):
    target=prefix[-1][2]
    p=fourth_seat(target)
    hand=list(hands[p])
    for _,moves,_ in prefix:
        for seat,card in moves:
            if seat==p:
                hand.remove(card)
    return tuple(hand),target,p


class FourthFiveTests(unittest.TestCase):
    def test_designations_distinct(self):
        for target in range(1,11):
            seats=set(designated_seats(target,"target"))
            seats.add(third_seat(target))
            seats.add(fourth_seat(target))
            self.assertEqual(len(seats),4)

    def test_wrong_opening_is_rejected(self):
        with self.assertRaises(ValueError):
            FourthFive(base=object())

    def test_earlier_plays_identical(self):
        base=five_champion()
        challenger=FourthFive(base)
        for seed in range(87999000,87999030):
            hands=deal(5,Random(seed))
            _,history=play(hands,base,trace=True)
            left=[list(h) for h in hands]
            for i,(target,moves,_) in enumerate(history[:4]):
                for p in range(5):
                    self.assertEqual(challenger(tuple(left[p]),target,history[:i],p,Random(7)),
                                     base(tuple(left[p]),target,history[:i],p,Random(8)))
                for p,v in moves:
                    left[p].remove(v)

    def test_single_seat_scores_match_independent_exact_solver(self):
        checked=0
        for seed in range(87999100,87999200):
            hands=deal(5,Random(seed))
            _,history=play(hands,five_champion(),trace=True)
            if len(history)<5:
                continue
            prefix=history[:4]
            hand,target,p=observation(hands,prefix)
            if hand[0]==hand[1]:
                continue
            self.assertEqual(fourth_scores(hand,target,prefix,p,coordinated=False),
                             five_scores(five_champion(),hand,target,prefix,p))
            checked+=1
            if checked>=5:
                break
        self.assertEqual(checked,5)

    def test_third_table_uses_legal_public_history(self):
        checked=0
        for seed in range(87999300,87999360):
            hands=deal(5,Random(seed))
            _,history=play(hands,five_champion(),trace=True)
            if len(history)<5:
                continue
            prefix=history[:4]
            target=prefix[-1][2]
            table=public_third_table(prefix)
            if not table:
                continue
            p=third_seat(target)
            left=list(hands[p])
            for _,moves,_ in prefix:
                for seat,v in moves:
                    if seat==p:
                        left.remove(v)
            pair=tuple(sorted(left))
            self.assertTrue(prior_play_compatible(five_champion(),pair,prefix,p))
            self.assertIn(pair,table)
            self.assertEqual(table[pair],ThirdFive(five_champion())(
                pair,target,prefix,p,Random(99)))
            checked+=1
            if checked>=5:
                break
        self.assertEqual(checked,5)

    def test_exact_private_posterior_never_reduces_conditional_win_chance(self):
        checked=changed=0
        for seed in range(87999400,87999540):
            hands=deal(5,Random(seed))
            _,history=play(hands,five_champion(),trace=True)
            if len(history)<5:
                continue
            prefix=history[:4]
            hand,target,p=observation(hands,prefix)
            if hand[0]==hand[1]:
                continue
            old=ThirdFive(five_champion())(hand,target,prefix,p,Random(0))
            new=FourthFive()(hand,target,prefix,p,Random(99))
            s0,s1,n=fourth_scores(hand,target,prefix,p)
            self.assertGreater(n,0)
            self.assertGreaterEqual({hand[0]:s0,hand[1]:s1}[new],
                                    {hand[0]:s0,hand[1]:s1}[old])
            changed+=int(new!=old)
            checked+=1
            if checked>=12:
                break
        self.assertEqual(checked,12)
        print("FOURTH_FIVE_LOCAL_CHANGES",changed,"of",checked,flush=True)

    def test_game_replay_and_one_card_rule(self):
        for seed in range(87999600,87999650):
            hands=deal(5,Random(seed))
            for policy in (ThirdFive(five_champion()),FourthFive()):
                win,trace=play(hands,policy,Random(seed+10000000),
                               trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(hands,trace)>10,win)
                for _,moves,_ in trace:
                    self.assertEqual(len(moves),5)
                self.assertEqual(Counter(v for h in hands for v in h),
                                 Counter({v:3 for v in range(1,11)}))


    def test_frozen_independent_holdout_regressions_and_rescues(self):
        # These cases were extracted only after BOTH reserved independent
        # 10,000-deal verification cohorts had already completed. No tuning.
        baseline=ThirdFive(five_champion())
        candidate=FourthFive()
        for seed, expected in (
            (88000184, (False, True)),
            (88000360, (True, False)),
            (88100007, (False, True)),
            (88100164, (True, False)),
        ):
            hands=deal(5,Random(seed))
            result=(play(hands,baseline,cards_per_turn=1),
                    play(hands,candidate,cards_per_turn=1))
            self.assertEqual(result,expected)


if __name__=="__main__":
    unittest.main()
