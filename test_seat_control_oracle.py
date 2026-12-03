"""Independent parity and legal-boundary tests for seat-control ceilings."""
import unittest
from itertools import product
from random import Random

from game import deal, play
from final_round_reservation import omniscient_two_round_possible
from fourth_five import FourthFive
from third_six import ThirdSix
from joint_three_six import JointThreeSix
from seat_control_oracle import (
    OPENING_ROUNDS, SPECIALISTS, advance, cohort, evaluate_deal,
    minimum_control, nomination, opening_policy, remaining_after_opening,
    two_round_win,
)


class SeatControlOracleTests(unittest.TestCase):
    def test_one_card_engine_and_unequal_hand_sizes(self):
        for players in (4, 5, 6):
            hands = deal(players, Random(997+players))
            self.assertEqual(sum(map(len,hands)), 30)
            won, history = play(hands, opening_policy(players), trace=True,
                                cards_per_turn=1)
            self.assertTrue(history)
            for _, moves, _ in history:
                self.assertEqual(len(moves), len({p for p,_ in moves}))
            if players == 4:
                self.assertEqual(tuple(map(len,hands)), (8,8,7,7))

    def test_exhaustive_omniscient_six_matches_independent_existing_solver(self):
        for seed in range(91600000,91600028):
            hands = deal(6,Random(seed))
            base = opening_policy(6)
            win,history = play(hands,base,trace=True)
            r=OPENING_ROUNDS[6]
            k = evaluate_deal(6,hands,check_replay=True)
            if len(history) <= r:
                self.assertTrue(win)
                self.assertEqual(k,0)
            else:
                left=remaining_after_opening(hands,history,r)
                expected=omniscient_two_round_possible(left,history[r-1][2])
                self.assertEqual(k<=6,expected)

    def test_full_enumerator_independent_round_replay(self):
        # Verify the oracle's scoring against manual Counter-free value tallies.
        for players in (4,5,6):
            for seed in range(91600040,91600044):
                hands=deal(players,Random(seed))
                base=opening_policy(players)
                _,hist=play(hands,base,trace=True)
                r=OPENING_ROUNDS[players]
                if len(hist)<=r:
                    continue
                left=remaining_after_opening(hands,hist,r)
                target=hist[r-1][2]
                for chosen in list(product(*[tuple(sorted(set(h))) for h in left]))[:70]:
                    a=two_round_win(target,left,chosen)
                    counts=[chosen.count(x) for x in range(1,11)]
                    t=target
                    while t<=10 and counts[t-1]==1:
                        t+=1
                    tail=[]
                    for h,c in zip(left,chosen):
                        rest=list(h);rest.remove(c);tail.extend(rest)
                    count2=[tail.count(x) for x in range(1,11)]
                    while t<=10 and count2[t-1]==1:
                        t+=1
                    self.assertEqual(a,t>10)

    def test_specialist_ceilings_bound_actual_legal_policies(self):
        champions={4:opening_policy(4),5:FourthFive(),
                   6:ThirdSix()}
        for players in (4,5,6):
            r=OPENING_ROUNDS[players]
            for seed in range(91600060,91600066):
                hands=deal(players,Random(seed))
                baseline_w,baseline_hist=play(hands,opening_policy(players),
                                              trace=True)
                win,history=play(hands,champions[players],trace=True)
                self.assertEqual(history[:r],baseline_hist[:r])
                if len(baseline_hist)>r:
                    k=minimum_control(hands,opening_policy(players),
                                      baseline_hist[:r],players)
                else:
                    k=0
                self.assertFalse(win and k>SPECIALISTS[players],
                                 (players,seed,k))

    def test_nominations_identical_to_existing_public_roles(self):
        from joint_six import nominated_seats
        from third_six import third_seat
        from joint_five import designated_seats
        from third_five import third_seat as fifth_third
        from fourth_five import fourth_seat
        for t in range(1,11):
            s6=nomination(6,t)
            self.assertEqual(s6[:3],(*nominated_seats(t),third_seat(t)))
            s5=nomination(5,t)
            self.assertEqual(s5[:4],(*designated_seats(t,"target"),
                                      fifth_third(t),fourth_seat(t)))


if __name__=="__main__":
    unittest.main()
