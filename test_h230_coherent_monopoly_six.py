"""H230 skeptical source tests: match every changed opening to its prior."""
import unittest
from collections import Counter
from random import Random

from exact_belief import prior_play_compatible
from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from game import deal, play
from h150_fanout_prefix_ceiling import opening_only
from h196_bidirectional_six import H196BidirectionalSix
from h229_private_monopoly_opening import H229Opening
from h230_coherent_monopoly_six import (
    H230CoherentSix, MODES, REFERENCE, SEEDS, COUNT, cohort)
from standard_champions import champion_standard


class H230Skeptic(unittest.TestCase):
    def test_original_one_card_four_five_six(self):
        for p, expected in ((4,(8,8,7,7)), (5,(6,)*5), (6,(5,)*6)):
            hands=deal(p,Random(1614600000+p))
            self.assertEqual(tuple(map(len,hands)),expected)
            self.assertEqual(Counter(v for h in hands for v in h),
                             Counter({v:3 for v in range(1,11)}))
            w,h=play(hands,champion_standard(p),
                     Random(99),trace=True,cards_per_turn=1)
            self.assertEqual(w,independent_replay(hands,h)>10)
            for rnd,(_before,moves,_after) in enumerate(h):
                self.assertEqual(tuple(s for s,_v in moves),
                                 tuple(s for s,hand in enumerate(hands)
                                       if len(hand)>rnd))

    def test_new_reference_ids_always_condition_on_correct_opening(self):
        for mode in MODES:
            old=H196BidirectionalSix()
            candidate=H230CoherentSix(mode)
            changed=0
            for k in range(50):
                hands=deal(6,Random(1615600000+100*k))
                _target, prior,_res=opening_only(hands,6,old)
                _target, changed_prior,_res=opening_only(hands,6,candidate)
                changed+=int(prior!=changed_prior)
            self.assertGreater(changed,0)

            for seed in (1616600000,1616600017,1616600092,1616600301):
                hands=deal(6,Random(seed))
                won,history=play(hands,candidate,Random(seed+10000000),
                                 trace=True,cards_per_turn=1)
                self.assertEqual(won,independent_replay(hands,history)>10)
                if len(history)<=3:
                    continue
                public=tuple(history[:3])
                table,mass,stat=exact_public_team_plan_six(
                    public,10000,2,"best",REFERENCE[mode],"initial","portfolio")
                if not table:
                    continue
                self.assertGreater(mass,0)
                self.assertGreaterEqual(stat[2],stat[1])
                remaining=[list(hand) for hand in hands]
                for _t,moves,_a in public:
                    for seat,value in moves:
                        remaining[seat].remove(value)
                reference=H229Opening(6,mode)
                for seat in range(6):
                    own=tuple(sorted(remaining[seat]))
                    self.assertTrue(prior_play_compatible(
                        reference,own,public,seat))
                    self.assertIn(own,table[seat])
                    self.assertEqual(dict(history[3][1])[seat],table[seat][own])

    def test_frozen_control_and_disjoint_development(self):
        self.assertEqual(SEEDS,(1611600000,1612600000))
        self.assertEqual(COUNT,600)
        self.assertRaises(ValueError,H230CoherentSix,"unknown")
        self.assertRaises(ValueError,H230CoherentSix,MODES[0],100)
        self.assertRaises(ValueError,cohort,1601600000,3)
        self.assertRaises(ValueError,cohort,SEEDS[0],601)
        self.assertEqual(tuple(REFERENCE),MODES)


if __name__=="__main__":
    unittest.main()
