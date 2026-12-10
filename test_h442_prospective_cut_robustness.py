"""H442 prospective cohort source skeptical physical/cut-semantic tests."""
import unittest
from collections import Counter
from random import Random
from game import deal,play
from standard_champions import champion_standard
from h433_temporal_cut_spectrum_standard import CUT,ROUNDS,BEFORE,cut_spectrum
from h442_prospective_cut_robustness import STARTS


class H442Tests(unittest.TestCase):
    def test_frozen_disjoint_original_cohorts(self):
        all_seeds=set()
        for players,starts in STARTS.items():
            self.assertIn(players,(4,5,6))
            for start in starts:
                s=set(range(start,start+300))
                self.assertFalse(all_seeds & s)
                all_seeds |= s
        self.assertEqual(len(all_seeds),1800)

    def test_original_all_count_remaining_geometry(self):
        for players in (4,5,6):
            for seed in (20406669990,20406669991,20406669992):
                hands=deal(players,Random(seed))
                self.assertEqual(tuple(map(len,hands)),(8,8,7,7) if players==4 else (30//players,)*players)
                won,hist=play(hands,champion_standard(players),
                              Random(seed+10000000),trace=True,cards_per_turn=1)
                self.assertLessEqual(len(hist),ROUNDS[players])
                self.assertTrue(won or len(hist)==ROUNDS[players])
                self.assertTrue(all(len(moves)==players for _b,moves,_a in hist))
                if len(hist)>CUT[players]:
                    remaining=[list(h) for h in hands]
                    for _b,moves,_a in hist[:CUT[players]]:
                        for seat,value in moves:
                            remaining[seat].remove(value)
                    self.assertEqual(tuple(map(len,remaining)),BEFORE[players])
                    spec=cut_spectrum(players,hist[CUT[players]-1][2],remaining)
                    self.assertTrue(isinstance(spec["winning_cuts"],tuple))


if __name__=="__main__":
    unittest.main()
