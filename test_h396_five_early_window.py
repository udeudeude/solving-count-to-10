"""Independent checks of H396 source and original physical privacy invariant."""
import unittest
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from h390_private_time_windows import private_certificate
from h396_five_early_window import H396Opening,H396Five,h396_plan,cohort,STARTS,GAMES


class TestH396(unittest.TestCase):
    def test_registered_and_disjoint(self):
        self.assertEqual(len(STARTS),2)
        self.assertGreaterEqual(STARTS[1]-STARTS[0],GAMES)
        with self.assertRaises(ValueError):
            cohort(STARTS[0]+1,2,0)
        with self.assertRaises(ValueError):
            H396Five("unregistered")
        with self.assertRaises(ValueError):
            h396_plan(())
    def test_mathematical_forced_slack_one(self):
        proof=private_certificate(5,(5,6),4,3)
        self.assertEqual((proof["status"],proof["forced_now"]),("forced",5))
    def test_authentic_five_first_four_and_full_replay(self):
        for seed in STARTS:
            physical=deal(5,Random(seed))
            self.assertEqual(tuple(map(len,physical)),(6,)*5)
            old,H216=H396Opening(),H396Five()
            w,trace=play(physical,H216,Random(seed+10000000),
                         cards_per_turn=1,trace=True)
            self.assertEqual(independent_replay(physical,trace)>10,w)
            self.assertTrue(w or len(trace)==6)
            if len(trace)>=4 and trace[3][2]<=10:
                t,meta=h396_plan(trace[:4])
                self.assertIn(meta[-1],("rank_dead_or_already_done",
                    "computational_fallback","exact_original_posterior"))
                if t:
                    rem=[list(h) for h in physical]
                    for _before,moves,_a in trace[:4]:
                        for seat,v in moves: rem[seat].remove(v)
                    for seat in range(5):
                        self.assertIn(tuple(sorted(rem[seat])),t[seat])
    def test_paired_binary_statistics(self):
        from h396_five_early_window import paired
        v=paired([1,0,1,1],[0,1,1,0])
        self.assertEqual((v["rescues"],v["regressions"]),(2,1))


if __name__=="__main__":
    unittest.main()
