"""Skeptical H196 source game, exact conditional score and legal own-hand test."""
import unittest
from random import Random
from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from game import deal,play
from standard_champions import pre_h191_standard
from h194_public_portfolio_six import H194PortfolioSix
from h196_bidirectional_six import H196BidirectionalSix,exact_paired_p

class BidirectionalSixTests(unittest.TestCase):
    def test_frozen_parameters(self):
        for kwargs in ({"cap":2000},{"passes":1}):
            with self.assertRaises(ValueError):H196BidirectionalSix(**kwargs)

    def test_exact_binomial_pairing(self):
        self.assertEqual(exact_paired_p(0,0),1.0)
        self.assertEqual(exact_paired_p(0,5),0.0625)
        self.assertEqual(exact_paired_p(3,3),1.0)

    def test_all_primary_standard_engines(self):
        from collections import Counter
        for players in (4,5,6):
            for seed in (19610,19611,19612):
                physical=deal(players,Random(seed))
                expected=(8,8,7,7) if players==4 else (30//players,)*players
                self.assertEqual(tuple(map(len,physical)),expected)
                self.assertEqual(Counter(x for h in physical for x in h),
                                 Counter({v:3 for v in range(1,11)}))
                # Independent original-engine one-card replay with a simple
                # policy avoids time-consuming unrelated champion evaluation.
                won,history=play(physical,lambda h,t,hi,p,r: min(h),
                                 Random(seed+100),trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(physical,history)>10,won)
                for roundno,(_,moves,_) in enumerate(history):
                    self.assertEqual(tuple(p for p,_v in moves),
                                     tuple(p for p,h in enumerate(physical)
                                           if len(h)>roundno))

    def test_original_game_privacy_opening_and_posterior(self):
        eligible=0
        for seed in (1030600004,1031600014,1966201,1966202,1966203):
            physical=deal(6,Random(seed))
            traces=[]
            for policy in (pre_h191_standard(6),H194PortfolioSix(),
                           H196BidirectionalSix()):
                won,history=play(physical,policy,Random(seed+10000000),
                                 trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(physical,history)>10,won)
                traces.append(history)
            self.assertEqual(traces[0][:3],traces[1][:3])
            self.assertEqual(traces[0][:3],traces[2][:3])
            if len(traces[0])<=3:continue
            public=tuple(traces[0][:3])
            a,ma,sa=exact_public_team_plan_six(
                public,10000,2,"forward","h116","initial","baseline")
            b,mb,sb=exact_public_team_plan_six(
                public,10000,2,"forward","h116","initial","portfolio")
            c,mc,sc=exact_public_team_plan_six(
                public,10000,2,"best","h116","initial","portfolio")
            self.assertEqual(bool(a),bool(b))
            self.assertEqual(bool(b),bool(c))
            if not c:continue
            eligible+=1
            self.assertEqual(ma,mb)
            self.assertEqual(mb,mc)
            self.assertLessEqual(sa[2],sb[2])
            self.assertLessEqual(sb[2],sc[2])
            remaining=[list(h) for h in physical]
            for _,moves,_ in public:
                for seat,value in moves:remaining[seat].remove(value)
            for seat,own in enumerate(remaining):
                pair=tuple(sorted(own))
                self.assertIn(pair,c[seat])
                self.assertEqual(dict(traces[2][3][1])[seat],c[seat][pair])
        self.assertGreater(eligible,0)

if __name__=="__main__":unittest.main()
