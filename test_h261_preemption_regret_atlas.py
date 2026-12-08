"""H261 after-game audits and unchanged standard engine."""
import unittest
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h260_short_ten_preemption import H260CoherentFour,SEEDS,GAMES
from h261_preemption_regret_atlas import offline_left,census


class H261Skeptics(unittest.TestCase):
    def test_physical_after_game_reconstruction(self):
        original=((1,2,10),(3,4),(5,10),(6,7))
        prior=((1,((0,1),(1,3),(2,5),(3,6)),2),)
        self.assertEqual(offline_left(original,prior),((2,10),(4,),(10,),(7,)))
    def test_independent_original_changed_opening_witness(self):
        seed=1791400023
        physical=deal(4,Random(seed))
        c,old=play(physical,champion_standard(4),Random(seed+10_000_000),
                   trace=True,cards_per_turn=1)
        k,new=play(physical,H260CoherentFour(),Random(seed+10_000_000),
                   trace=True,cards_per_turn=1)
        self.assertEqual(old[:5],new[:5])
        self.assertNotEqual(old[:6],new[:6])
        self.assertNotEqual(dict(old[5][1])[3],dict(new[5][1])[3])
        self.assertEqual((independent_replay(physical,old)>10),c)
        self.assertEqual((independent_replay(physical,new)>10),k)
    def test_smoke_and_seed_guard(self):
        for start in SEEDS:
            r=census(start,3)
            self.assertEqual(r["counts"]["games"],3)
        with self.assertRaises(ValueError):
            census(SEEDS[0]+1,2)
        with self.assertRaises(ValueError):
            census(SEEDS[0],GAMES+1)


if __name__=="__main__":
    unittest.main()
