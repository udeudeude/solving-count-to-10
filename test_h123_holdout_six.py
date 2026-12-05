"""H123 frozen holdout code and independent small source replay."""
import unittest
from random import Random
from game import deal, play
from h123_holdout_six import cohort, exact_paired_p
from h121_h116_ablation_six import H121ExactChampionSix
from h122_physical_posterior_six import CorrectedTeamSix
from standard_champions import champion_standard
from final_round_reservation import independent_replay


class H123HoldoutTests(unittest.TestCase):
    def test_paired_probability(self):
        self.assertEqual(exact_paired_p(0,0),1.)
        self.assertEqual(exact_paired_p(3,0),0.25)
        self.assertEqual(exact_paired_p(4,1),0.375)
    def test_original_one_card_engine_and_same_opening(self):
        for seed in range(994600000,994600006):
            physical=deal(6,Random(seed))
            traces=[]
            for strategy in (champion_standard(6),
                             H121ExactChampionSix(10000,2),
                             CorrectedTeamSix(10000,False,2)):
                won,trace=play(physical,strategy,Random(seed+10_000_000),
                               cards_per_turn=1,trace=True)
                self.assertEqual((independent_replay(physical,trace)>10),won)
                traces.append(trace)
            self.assertEqual(traces[0][:3],traces[1][:3])
            self.assertEqual(traces[0][:3],traces[2][:3])
    def test_runner_uses_only_nonholdout_smoke_seed(self):
        data=cohort(995600100,2,2)
        self.assertEqual({k:len(v) for k,v in data.items()},
                         {"h116":2,
                          "legacy_unsignaled_10000":2,
                          "corrected_unsignaled_10000":2})


if __name__=="__main__":
    unittest.main()
