"""H201 independent original-game skepticism for four public seat orders."""
import unittest
from collections import Counter
from random import Random

from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from game import deal,play
from h196_bidirectional_six import H196BidirectionalSix
from h201_seat_order_six import H201InterleavedSix,paired_p
from standard_champions import pre_h191_standard,champion_standard


class H201Tests(unittest.TestCase):
    def test_parameters_exact_p_and_frozen_champion(self):
        with self.assertRaises(ValueError):H201InterleavedSix(2000)
        self.assertEqual(paired_p(0,0),1.0)
        self.assertEqual(paired_p(0,5),.0625)
        self.assertEqual(paired_p(3,3),1)
        self.assertEqual(champion_standard(6),H196BidirectionalSix())

    def test_foundation_all_primary_standard_variants(self):
        for count,shape in ((4,(8,8,7,7)),(5,(6,)*5),(6,(5,)*6)):
            for seed in (20100+count,20110+count):
                hands=deal(count,Random(seed))
                self.assertEqual(tuple(map(len,hands)),shape)
                self.assertEqual(Counter(x for h in hands for x in h),
                                 Counter({v:3 for v in range(1,11)}))
                won,history=play(hands,lambda h,t,hi,p,r:min(h),
                                 trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(hands,history)>10,won)
                for rnd,(_,moves,_) in enumerate(history):
                    self.assertEqual(tuple(p for p,_ in moves),
                        tuple(p for p,h in enumerate(hands) if len(h)>rnd))

    def test_h201_score_dominance_and_real_action_privacy(self):
        eligible=0
        for seed in (1080600000,1080600001,1080600002,1081600000,
                     1081600001,1081600002,20160600):
            physical=deal(6,Random(seed))
            histories={}
            for name,policy in (("h126",pre_h191_standard(6)),
                                ("h196",H196BidirectionalSix()),
                                ("h201",H201InterleavedSix())):
                won,trace=play(physical,policy,Random(seed+10000000),
                               trace=True,cards_per_turn=1)
                histories[name]=trace
                self.assertEqual(independent_replay(physical,trace)>10,won)
            self.assertEqual(histories["h126"][:3],histories["h196"][:3])
            self.assertEqual(histories["h126"][:3],histories["h201"][:3])
            if len(histories["h126"])<=3:continue
            prefix=tuple(histories["h126"][:3])
            t2,m2,s2=exact_public_team_plan_six(
                prefix,10000,2,"best","h116","initial","portfolio")
            t4,m4,s4=exact_public_team_plan_six(
                prefix,10000,2,"best_four","h116","initial","portfolio")
            self.assertEqual(bool(t2),bool(t4))
            self.assertEqual(m2,m4)
            self.assertGreaterEqual(s4[2],s2[2])
            if t4:
                eligible+=1
                rem=[list(h) for h in physical]
                for _,moves,_ in prefix:
                    for p,v in moves:rem[p].remove(v)
                for p,hand in enumerate(rem):
                    pair=tuple(sorted(hand))
                    self.assertIn(pair,t4[p])
                    self.assertEqual(dict(histories["h201"][3][1])[p],
                                     t4[p][pair])
        self.assertGreater(eligible,0)

if __name__=="__main__":
    unittest.main()
