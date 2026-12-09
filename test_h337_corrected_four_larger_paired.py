"""Independent skepticism for H337 genuine seven-round FOUR games."""
import unittest
from game import deal, play
from random import Random
from h337_corrected_four_larger_paired import evaluate, STARTS, N
from h220_coherent_guard_four import H220CoherentFour
from h262_public_ten_mutex import H262CoherentFour
from final_round_reservation import independent_replay

class H337Tests(unittest.TestCase):
    def test_small_paired_original_deals_and_horizon(self):
        for start in STARTS:
            result=evaluate(start,4)
            self.assertEqual(result["stats"]["games"],4)
            self.assertEqual(result["stats"]["first_five_rounds_identical"],4)
            self.assertTrue(result["true_seven_full_rounds"])
            self.assertGreaterEqual(result["paired_exact_p"],0)
        with self.assertRaises(ValueError):
            evaluate(STARTS[0]+1,2)
        with self.assertRaises(ValueError):
            evaluate(STARTS[0],N+1)

    def test_policies_do_not_play_after_seven(self):
        for seed in range(9):
            cards=deal(4,Random(seed))
            for policy in (H220CoherentFour(),H262CoherentFour()):
                won,transcript=play(cards,policy,trace=True)
                self.assertLessEqual(len(transcript),7)
                self.assertEqual(independent_replay(cards,transcript)>10,won)
                self.assertTrue(all(len(moves)==4 for _,moves,_ in transcript))

if __name__=="__main__":unittest.main()
