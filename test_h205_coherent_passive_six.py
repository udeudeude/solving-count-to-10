"""H205 skeptical original-engine and changed-posterior tests."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from exact_belief import prior_play_compatible
from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from h150_fanout_prefix_ceiling import opening_only
from h186_count_certificate_standard import SIZES
from h205_coherent_passive_six import (
    H205CoherentPassiveSix, REFERENCE_IDS, SEEDS, COUNT, opening, cohort,
)


class H205Skeptic(unittest.TestCase):
    def test_one_card_original_deck_and_unequal_hand_lengths(self):
        for players in (4,5,6):
            for k in range(6):
                physical=deal(players,Random(1205500000+players*100+k))
                self.assertEqual(tuple(map(len,physical)),SIZES[players])
                self.assertEqual(Counter(x for hand in physical for x in hand),
                                 Counter({v:3 for v in range(1,11)}))
                won,history=play(physical,lambda h,t,hi,p,r:min(h),
                                 Random(9),trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(physical,history)>10,won)
                for rid,(_target,moves,_after) in enumerate(history):
                    self.assertEqual(tuple(p for p,v in moves),tuple(
                        p for p,hand in enumerate(physical) if rid<len(hand)))

    def test_frozen_protocol_controls(self):
        self.assertEqual(SEEDS,(1205600000,1206600000))
        self.assertEqual(COUNT,320)
        for mode in ("trained","highest"):
            self.assertEqual(H205CoherentPassiveSix(mode).mode,mode)
        for invalid in ("random","learned","lowest"):
            with self.assertRaises(ValueError): H205CoherentPassiveSix(invalid)
            with self.assertRaises(ValueError): opening(invalid)
        with self.assertRaises(ValueError): H205CoherentPassiveSix("trained",100)
        with self.assertRaises(ValueError): H205CoherentPassiveSix("trained",10000,3)
        with self.assertRaises(ValueError): cohort(2,3,0)

    def test_true_private_pairs_fit_altered_opening(self):
        planned={mode:0 for mode in REFERENCE_IDS}
        for mode in REFERENCE_IDS:
            base=opening(mode)
            rule=H205CoherentPassiveSix(mode)
            for seed in range(1205700000,1205700050):
                physical=deal(6,Random(seed))
                target,prefix,left=opening_only(physical,6,base)
                # All live choices, including the terminal, are from own
                # hand and public history only.
                won,history=play(physical,rule,Random(seed+10000000),
                                 trace=True,cards_per_turn=1)
                self.assertEqual(prefix,history[:len(prefix)])
                self.assertEqual(independent_replay(physical,history)>10,won)
                if len(prefix)!=3 or target>10:
                    continue
                for seat,hand in enumerate(left):
                    self.assertTrue(prior_play_compatible(
                        base,tuple(sorted(hand)),prefix,seat))
                tables,mass,info=exact_public_team_plan_six(
                    prefix,10000,2,"best",REFERENCE_IDS[mode],
                    "initial","portfolio")
                if tables:
                    planned[mode]+=1
                    self.assertGreater(mass,0)
                    self.assertGreaterEqual(info[2],info[1])
                    for seat,hand in enumerate(left):
                        self.assertIn(tuple(sorted(hand)),tables[seat])
                if planned[mode]>=2:
                    break
        for mode in planned:
            self.assertGreater(planned[mode],0)


if __name__=="__main__": unittest.main()
