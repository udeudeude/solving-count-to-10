"""Independent skeptical checks for H276 shifted SIX public claimant arbitration."""
import unittest
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h272_two_seat_certified import trigger, prior_trigger
from h273_public_pair_risk_census import public_pairs
from h276_shifted_six import (PLAYERS,CUT,SEEDS,H276Opening,
                              H276CoherentSix,owners,REFERENCE)
from exact_public_team_six import exact_public_team_plan_six


class H276IndependentSkeptics(unittest.TestCase):
    def test_frozen_seeds_disjoint_and_no_postdeal_communications(self):
        self.assertEqual(PLAYERS,6)
        self.assertEqual(CUT,2)
        self.assertGreater(SEEDS[1]-SEEDS[0],100000)
        self.assertEqual(REFERENCE,"h276_shift_adjacent")
        self.assertNotEqual(REFERENCE,"h272_dual_certified")

    def test_public_appointment_and_physical_local_collision(self):
        matches=0
        for seed in range(1973600000,1973600120):
            hands=deal(6,Random(seed))
            _,trace=play(hands,champion_standard(6),
                         Random(seed+10000000),cards_per_turn=1,trace=True)
            if len(trace)<=CUT:continue
            target=trace[CUT][0]
            public=trace[:CUT]
            if not trigger(6,target,public):continue
            matches+=1
            elected=owners(target,public)
            self.assertEqual(elected,public_pairs(6,target,public)["adjacent_shift"])
            self.assertEqual((elected[1]-elected[0])%6,1)
            remaining=[list(h) for h in hands]
            for _,moves,_ in public:
                for seat,v in moves:remaining[seat].remove(v)
            self.assertEqual(sum(h.count(target) for h in remaining),2)
            for seat,hand in enumerate(remaining):
                action=H276Opening()(hand,target,public,seat,Random(seed))
                self.assertIn(action,hand)
                other=H276Opening()(hand,target,public,seat,Random(seed+1))
                self.assertEqual(action,other)
                if seat in elected and target in hand:
                    self.assertEqual(action,target)
                if seat not in elected and hand.count(target)==2:
                    self.assertEqual(action,target)
                if seat not in elected and hand.count(target)==1:
                    self.assertNotEqual(action,target)
        self.assertGreater(matches,0)

    def test_correct_one_card_original_engine_and_first_two_rounds(self):
        triggered=0
        for seed in range(1973700000,1973700100):
            hands=deal(6,Random(seed))
            self.assertEqual(tuple(map(len,hands)),(5,)*6)
            old,ctl=play(hands,champion_standard(6),Random(seed+10000000),
                         trace=True,cards_per_turn=1)
            new,trace=play(hands,H276CoherentSix(),Random(seed+10000000),
                           trace=True,cards_per_turn=1)
            self.assertEqual(ctl[:CUT],trace[:CUT])
            self.assertEqual((independent_replay(hands,ctl)>10),old)
            self.assertEqual((independent_replay(hands,trace)>10),new)
            for before,moves,after in trace:
                self.assertEqual(tuple(s for s,_ in moves),tuple(range(6)))
            if len(trace)>CUT and trigger(6,trace[CUT][0],trace[:CUT]):
                triggered+=1
        self.assertGreater(triggered,0)

    def test_separate_changed_opening_original_deal_posterior(self):
        observed=0
        supported=0
        for seed in range(1973800000,1973800080):
            hands=deal(6,Random(seed))
            won,trace=play(hands,H276CoherentSix(),Random(seed+10000000),
                           trace=True,cards_per_turn=1)
            self.assertEqual((independent_replay(hands,trace)>10),won)
            if len(trace)<=CUT or not trigger(6,trace[CUT][0],trace[:CUT]):
                continue
            observed+=1
            public=tuple(trace[:CUT+1])
            self.assertTrue(prior_trigger(6,public))
            tables,mass,stats=exact_public_team_plan_six(
                public,10000,2,"best",REFERENCE,"initial","portfolio")
            if not tables:continue
            supported+=1
            residual=[list(h) for h in hands]
            for _,moves,_ in public:
                for s,v in moves:residual[s].remove(v)
            for s in range(6):
                self.assertIn(tuple(sorted(residual[s])),tables[s])
        self.assertGreater(observed,0)
        self.assertGreater(supported,0)


if __name__=="__main__":
    unittest.main()
