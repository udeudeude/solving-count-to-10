"""H225 skeptical source-engine, original-deal and legal decentralized choices."""
import unittest
from random import Random

from game import deal,play
from final_round_reservation import independent_replay
from exact_public_team_six import exact_public_team_plan_six
from h196_bidirectional_six import H196BidirectionalSix
from h225_interleaved_six import H225InterleavedSix,cohort,SEEDS,DEVELOPMENT_COUNT


class H225Skeptic(unittest.TestCase):
    def test_standard_source_engine_four_five_six(self):
        for p,sizes in ((4,(8,8,7,7)),(5,(6,)*5),(6,(5,)*6)):
            hands=deal(p,Random(1563500000+p))
            self.assertEqual(tuple(map(len,hands)),sizes)
            self.assertEqual(sorted(v for h in hands for v in h),
                             [v for v in range(1,11) for _ in range(3)])
            won,trace=play(hands,lambda hand,t,h,seat,rng:min(hand),
                           Random(1563600000+p),trace=True,cards_per_turn=1)
            self.assertEqual(independent_replay(hands,trace)>10,won)
            for r,(_before,moves,_after) in enumerate(trace):
                self.assertEqual(tuple(seat for seat,_ in moves),
                                 tuple(i for i,h in enumerate(hands) if len(h)>r))

    def test_same_opening_and_physical_decisions(self):
        for seed in (1563600011,1563600012,1563600013,1563600014):
            hands=deal(6,Random(seed))
            a,at=play(hands,H196BidirectionalSix(),Random(seed+10000000),
                      trace=True,cards_per_turn=1)
            b,bt=play(hands,H225InterleavedSix(),Random(seed+10000000),
                      trace=True,cards_per_turn=1)
            self.assertEqual(at[:3],bt[:3])
            self.assertEqual(independent_replay(hands,at)>10,a)
            self.assertEqual(independent_replay(hands,bt)>10,b)
            if len(at)>3:
                old,om,os=exact_public_team_plan_six(
                    at[:3],10000,2,"best","h116","initial","portfolio")
                new,nm,ns=exact_public_team_plan_six(
                    at[:3],10000,2,"best_four","h116","initial","portfolio")
                self.assertEqual(om,nm)
                self.assertEqual(bool(old),bool(new))
                self.assertGreaterEqual(ns[2],os[2])
                if new:
                    remaining=[list(h) for h in hands]
                    for _t,moves,_aft in at[:3]:
                        for seat,v in moves:remaining[seat].remove(v)
                    for seat,hand in enumerate(remaining):
                        own=tuple(sorted(hand))
                        self.assertIn(own,new[seat])
                        self.assertEqual(dict(bt[3][1])[seat],new[seat][own])

    def test_only_frozen_development_starts(self):
        self.assertEqual(DEVELOPMENT_COUNT,400)
        self.assertEqual(len(SEEDS),2)
        self.assertRaises(ValueError,cohort,SEEDS[0]+1,2)
        self.assertRaises(ValueError,cohort,SEEDS[1],401)


if __name__=="__main__":
    unittest.main()
