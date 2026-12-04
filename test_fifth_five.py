"""Skeptical physical-posterior, legality, and policy-parity checks for FifthFive."""
from collections import Counter
from random import Random
import unittest

from game import deal, play
from five_exact import five_champion, five_scores
from fourth_five import FourthFive, fourth_seat
from fifth_five import FifthFive, fifth_seat, fifth_scores, public_fourth_table
from joint_five import designated_seats
from third_five import third_seat
from exact_belief import prior_play_compatible
from final_round_reservation import independent_replay


def representative():
    policy=five_champion()
    for seed in range(102100800,102101200):
        hands=deal(5,Random(seed))
        _,history=play(hands,policy,trace=True,cards_per_turn=1)
        if len(history)<5:
            continue
        h=history[:4]
        target=h[-1][2]
        left=[list(hand) for hand in hands]
        for _,moves,_ in h:
            for p,v in moves:
                left[p].remove(v)
        yield seed,h,target,left


class FifthFiveTests(unittest.TestCase):
    def test_nominations_cover_all_five_seats(self):
        for target in range(1,11):
            seats=set(designated_seats(target,"target"))
            seats.update((third_seat(target),fourth_seat(target),fifth_seat(target)))
            self.assertEqual(seats,set(range(5)))

    def test_original_first_four_rounds_unchanged(self):
        new=FifthFive()
        old=FourthFive()
        for seed in range(102100800,102100815):
            hands=deal(5,Random(seed))
            _,h0=play(hands,old,trace=True)
            _,h1=play(hands,new,trace=True)
            self.assertEqual(h0[:4],h1[:4])

    def test_physical_posterior_matches_independent_single_seat_solver(self):
        checked=0
        for seed,h,target,left in representative():
            p=fifth_seat(target)
            pair=tuple(sorted(left[p]))
            if pair[0]==pair[1]:
                continue
            a=fifth_scores(pair,target,h,p,coordinated=False)
            b=five_scores(five_champion(),pair,target,h,p)
            self.assertEqual(a,b,("independent original prior",seed))
            checked+=1
            if checked>=4:
                break
        self.assertEqual(checked,4)

    def test_fourth_teammate_hypothetical_table_matches_actual(self):
        checked=0
        for seed,h,target,left in representative():
            p=fourth_seat(target)
            pair=tuple(sorted(left[p]))
            if pair[0]==pair[1]:
                continue
            # Conditional on an actual private pair this really is a
            # compatible original opening.
            self.assertTrue(prior_play_compatible(five_champion(),pair,h,p))
            prior=public_fourth_table(h)
            if not prior:
                continue
            self.assertEqual(prior[pair],FourthFive()(pair,target,h,p,Random(0)))
            checked+=1
            if checked>=3:
                break
        self.assertEqual(checked,3)

    def test_conditional_expected_value_cannot_decline(self):
        checked=changes=0
        old=FourthFive()
        new=FifthFive()
        for seed,h,target,left in representative():
            p=fifth_seat(target)
            pair=tuple(sorted(left[p]))
            if pair[0]==pair[1]:
                continue
            if any(sum(v==number for _,moves,_ in h for _,v in moves)==3
                   for number in range(target,11)):
                continue
            w0,w1,n=fifth_scores(pair,target,h,p)
            self.assertGreater(n,0)
            former=old(pair,target,h,p,Random(0))
            chosen=new(pair,target,h,p,Random(0))
            scores={pair[0]:w0,pair[1]:w1}
            self.assertIn(chosen,pair)
            self.assertGreaterEqual(scores[chosen],scores[former])
            changes+=int(former!=chosen)
            checked+=1
            if checked>=5:
                break
        self.assertEqual(checked,5)
        print("FIFTH_FIVE_PRIVATE_CHANGES",changes,checked,flush=True)

    def test_complete_one_card_replay_and_unequal_hand_controls(self):
        for players,policy in ((4, __import__("plurality_rescue").PluralityRescue()),
                               (5,FifthFive()),
                               (6,__import__("evolved_codebook").BookSix())):
            for seed in range(102101500,102101504):
                hands=deal(players,Random(seed))
                won,hist=play(hands,policy,trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(hands,hist)>10,won)
                self.assertEqual(Counter(v for h in hands for v in h),
                                 Counter({v:3 for v in range(1,11)}))
                for _,moves,_ in hist:
                    self.assertEqual(len(moves),len({p for p,_ in moves}))
                    self.assertLessEqual(len(moves),players)


if __name__=="__main__":
    unittest.main()
