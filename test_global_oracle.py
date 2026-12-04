"""Independent skeptical checks for global full-information upper bounds."""
import unittest
from random import Random
from game import deal, play
from global_oracle import deal_standard, replay_schedule, solve_oracle, replay_prefix
from two_round_independent import exhaustive_two_round, replay_two_round


class GlobalOracleTests(unittest.TestCase):
    def test_dealer_sizes_and_exact_engine_parity(self):
        for n in (4,5,6):
            for seed in range(139000001,139000008):
                hands=deal(n,Random(seed))
                self.assertEqual(deal_standard(n,seed),hands)
                self.assertEqual(sum(map(len,hands)),30)
                self.assertEqual([len(h) for h in hands],
                                 {4:[8,8,7,7],5:[6]*5,6:[5]*6}[n])

    def test_replayer_rejects_bad_moves(self):
        with self.assertRaises(AssertionError):
            replay_schedule([[1],[1]],[[(0,1)]],1)
        self.assertFalse(replay_two_round([[(0,1),(1,1)]]))

    def test_toy_exact_feasible_and_impossible(self):
        self.assertEqual(solve_oracle([[1],[1]],max_number=1).status,
                         "impossible")
        hands=[[1,2],[1,2]]
        answer=solve_oracle(hands,max_number=2)
        self.assertEqual(answer.status,"feasible")
        self.assertTrue(replay_schedule(hands,answer.schedule,2))

    def test_two_round_independent_cross_check(self):
        for n,seeds in ((5,(130000000,130000002,136500006)),
                        (6,(136600000,136600145,137600549))):
            for seed in seeds:
                hands=deal(n,Random(seed))
                exact,witness,_,_=exhaustive_two_round(hands)
                integer=solve_oracle(hands,max_win_rounds=2,time_limit=8)
                self.assertEqual(integer.status,
                                 "feasible" if exact else "impossible",
                                 (n,seed,integer.message))
                if witness is not None:
                    self.assertTrue(replay_two_round(witness))
                if integer.schedule:
                    self.assertTrue(replay_schedule(hands,integer.schedule))

    def test_four_three_round_boundary(self):
        for seed,expect in ((136400038,"impossible"),
                            (136400048,"feasible")):
            hands=deal(4,Random(seed))
            result=solve_oracle(hands,max_win_rounds=3,time_limit=8)
            self.assertEqual(result.status,expect,(seed,result.message))
            if result.schedule is not None:
                self.assertTrue(replay_schedule(hands,result.schedule))
        q=solve_oracle(deal(4,Random(136400038)),
                       max_win_rounds=4,time_limit=8)
        self.assertEqual(q.status,"feasible")
        self.assertLessEqual(q.completion_round,3)

    def test_hall_bottleneck_and_full_horizon_rescue(self):
        # TWO rounds can fail even though the full game is physically winnable.
        for n,seed in ((5,137500004),(6,137600549),(6,137600893)):
            hands=deal(n,Random(seed))
            yes,_,_,eligible=exhaustive_two_round(hands)
            self.assertFalse(yes)
            self.assertEqual(eligible==0,seed!=137600893)
            full=solve_oracle(hands,time_limit=8)
            self.assertEqual(full.status,"feasible",(n,seed,full.message))
            self.assertTrue(replay_schedule(hands,full.schedule))
        five=deal(5,Random(137500004))
        self.assertFalse(set(five[2]) & set(range(1,6)))
        six=deal(6,Random(137600549))
        seats={p for p,hand in enumerate(six)
               if set(hand) & {1,2,3,4}}
        self.assertEqual(seats,{1,2,3})

    def test_three_count_global_schedule_replay(self):
        for n in (4,5,6):
            for seed in (139400001,139500001,139600001):
                hands=deal(n,Random(seed))
                q=solve_oracle(hands,time_limit=8)
                self.assertEqual(q.status,"feasible",(n,seed,q.message))
                self.assertTrue(replay_schedule(hands,q.schedule))
                self.assertEqual(len(q.schedule),max(map(len,hands)))
                for r,row in enumerate(q.schedule):
                    self.assertEqual(len(row),
                                     sum(r<len(hand) for hand in hands))


if __name__=="__main__":
    unittest.main()
