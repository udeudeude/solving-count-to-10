"""H136 source-driven adversarial tests for all primary variants."""
import unittest
from random import Random
from game import deal, play
from h134_prefix_ceiling_standard import common_prefix, omniscient_two_rounds
from h136_matched_oracle_attribution import cohort, first_public_dead_rank, inspect_deal
from standard_champions import pre_h160_standard, pre_h141_five

class H136Tests(unittest.TestCase):
    def test_public_first_dead_and_skipped_rank(self):
        self.assertEqual(first_public_dead_rank(((1,((0,7),(1,7),(2,7)),1),)), (1,7))
        self.assertIsNone(first_public_dead_rank(((7,((0,7),(1,8)),9),)))
        self.assertEqual(first_public_dead_rank(((1,((0,1),(1,1)),1),
                    (1,((0,1),(1,5)),1))), (2,1))

    def test_all_counts_source_original_engine(self):
        for n in (4,5,6):
            for seed in range(866000000+1000*n,866000000+1000*n+3):
                won, possible, early, _ = inspect_deal(n, seed, audit=True)
                hands=deal(n,Random(seed))
                source_win,source_trace=play(hands,(pre_h141_five() if n==5 else pre_h160_standard(n)),
                    Random(seed+10000000),cards_per_turn=1,trace=True)
                target,public,residual=common_prefix(hands,n,seed)
                self.assertEqual(source_win,won)
                self.assertEqual(source_trace[:len(public)],public)
                self.assertEqual(omniscient_two_rounds(target,residual),possible)
                self.assertEqual(target>10,early)

    def test_disjoint_partition_for_each_count(self):
        for n in (4,5,6):
            stats=cohort(n,866100000+1000*n,3,audit=3)
            self.assertEqual(stats["omniscient_wins"],
                 stats["champion_wins"]+stats["feasible_champion_losses"])
            self.assertEqual(stats["deals"],
                 stats["omniscient_wins"]+stats["physically_impossible"])

if __name__=="__main__":
    unittest.main()
