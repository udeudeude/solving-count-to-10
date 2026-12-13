"""Independent validity checks for coherent H642 alternate opening (FOUR only)."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from final_round_reservation import independent_replay
from h637_tiered_filler_information import first_action
from h384_early_slot_coherent_four import H384Opening
from campaign_h642_coherent_four import (
    H642NewOpening,H642CoherentFour,LOW_SEATS,h642_coherent_plan,
    residual_after,STARTS)


class CoherentH642FourChecks(unittest.TestCase):
    def test_exact_first_row_chart_on_unseen_original_hands(self):
        policy = H642NewOpening()
        for seed in range(20708990000,20708990030):
            original=deal(4,Random(seed))
            for seat,hand in enumerate(original):
                counts=tuple(Counter(hand)[rank] for rank in range(1,11))
                expected=first_action(counts,seat,4,
                                      "low" if seat in LOW_SEATS else "high")
                self.assertEqual(
                    expected,policy(tuple(hand),1,(),seat,Random(0)))
                self.assertIn(expected,hand)

    def test_followup_uses_exact_frozen_h384_opening_on_same_private_observation(self):
        charter=H642NewOpening()
        reference=H384Opening()
        for seed in range(20708990000,20708990007):
            original=deal(4,Random(seed))
            _,trace=play(original,H642CoherentFour(),Random(seed),trace=True)
            if len(trace)<2:continue
            left=[list(h) for h in original]
            for index,row in enumerate(trace[:6]):
                if index:
                    before=row[0]
                    for seat in range(4):
                        a=charter(tuple(left[seat]),before,trace[:index],seat,Random(0))
                        b=reference(tuple(left[seat]),before,trace[:index],seat,Random(0))
                        self.assertEqual(a,b)
                for seat,v in row[1]:
                    left[seat].remove(v)

    def test_legality_and_exact_private_support(self):
        for seed in range(20708991000,20708991010):
            original=deal(4,Random(seed))
            won,history=play(original,H642CoherentFour(),Random(seed+10000000),
                             cards_per_turn=1,trace=True)
            self.assertEqual((independent_replay(original,history)>10),won)
            self.assertTrue(won or len(history)==7)
            self.assertLessEqual(len(history),7)
            for before,moves,after in history:
                self.assertEqual(tuple(seat for seat,_ in moves),(0,1,2,3))
            if len(history)>=7 and history[5][2]<=10:
                remaining=residual_after(original,history[:6])
                tables,info=h642_coherent_plan(history[:6])
                self.assertGreater(info[0],0)
                self.assertGreater(info[1],0)
                self.assertLessEqual(info[2],info[1])
                self.assertIn(remaining[0],tables[0])
                self.assertIn(remaining[1],tables[1])

    def test_rejects_nonpublic_or_invalid_game_shapes(self):
        with self.assertRaises(ValueError):h642_coherent_plan(())
        with self.assertRaises(ValueError):h642_coherent_plan(
            ((1,((0,1),(1,2)),2),)*6)
        with self.assertRaises(ValueError):H642NewOpening()(
            (1,2,3),2,(),1,Random(0))
        with self.assertRaises(ValueError):H642NewOpening()(
            (),1,(),1,Random(0))


if __name__=="__main__":
    unittest.main()
