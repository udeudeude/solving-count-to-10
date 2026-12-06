"""Skeptical H169: globally optimized FOUR endgame using original physical hands."""
import unittest
from random import Random

from game import deal,play
from h154_reserve_four import H154ReserveFour,reserve_four_plan
from h169_exact_global_four import H169GlobalFour,optimal_four_plan
from final_round_reservation import independent_replay
from standard_champions import champion_standard


class H169GlobalFourSkeptic(unittest.TestCase):
    def test_exact_global_never_regresses_conditional_mass(self):
        old=H154ReserveFour("reserve_triple_near",2)
        new=H169GlobalFour()
        checked=0
        for seed in range(970300000,970300016):
            physical=deal(4,Random(seed))
            self.assertEqual(tuple(map(len,physical)),(8,8,7,7))
            a,trace_a=play(physical,old,Random(seed+10000000),
                           trace=True,cards_per_turn=1)
            b,trace_b=play(physical,new,Random(seed+10000000),
                           trace=True,cards_per_turn=1)
            self.assertEqual(trace_a[:6],trace_b[:6])
            for win,trace in ((a,trace_a),(b,trace_b)):
                self.assertEqual(independent_replay(physical,trace)>10,win)
                self.assertTrue(all(
                    tuple(s for s,_ in moves)==(
                        (0,1,2,3) if rnd<7 else (0,1))
                    for rnd,(_,moves,_) in enumerate(trace)))
            if len(trace_a)<=6:continue
            checked+=1
            tables,info=optimal_four_plan(tuple(trace_a[:6]))
            old_table,old_info=reserve_four_plan(tuple(trace_a[:6]),
                                                "reserve_triple_near",2)
            self.assertEqual(info["h154"],old_info[1])
            self.assertEqual(info["mass"],old_info[2])
            self.assertGreaterEqual(info["h169"],info["h154"])
            self.assertEqual(info["h169"]-info["h154"],info["gain"])
            self.assertTrue(info["global_two_seat_optimum"])
            residual=[list(hand) for hand in physical]
            for _,moves,_ in trace_a[:6]:
                for s,v in moves:residual[s].remove(v)
            self.assertEqual(tuple(map(len,residual)),(2,2,1,1))
            for seat in (0,1):
                pair=tuple(sorted(residual[seat]))
                self.assertIn(pair,tables[seat])
                self.assertIn(tables[seat][pair],pair)
                self.assertIn(pair,old_table[seat])
        self.assertGreater(checked,0)

    def test_all_primary_standard_modes(self):
        for count,sizes in ((4,(8,8,7,7)),(5,(6,)*5),(6,(5,)*6)):
            hands=deal(count,Random(169000+count))
            self.assertEqual(tuple(map(len,hands)),sizes)
            win,history=play(hands,champion_standard(count),
                              cards_per_turn=1,trace=True)
            self.assertEqual(independent_replay(hands,history)>10,win)


if __name__=="__main__":
    unittest.main()
