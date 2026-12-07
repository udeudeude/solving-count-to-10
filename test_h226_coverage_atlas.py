"""H226 adversarial checks: no hidden-hand access by live actor; exact audit."""
import unittest
from random import Random

from game import deal, play
from h226_coverage_atlas import (
    classify_public, cohort, frozen_champion, STARTS, CUT, SIZES)
from h134_prefix_ceiling_standard import missing_rank_certificate
from final_round_reservation import independent_replay


class H226Skeptic(unittest.TestCase):
    def test_primary_one_card_source_and_real_private_hand(self):
        for p in (4,5,6):
            seed = 1573600000 + p
            hands = deal(p, Random(seed))
            self.assertEqual(tuple(map(len, hands)), SIZES[p])
            self.assertEqual(sorted(v for hand in hands for v in hand),
                             [v for v in range(1,11) for _ in range(3)])
            win, trace = play(hands, frozen_champion(p), Random(seed+10000000),
                              trace=True, cards_per_turn=1)
            self.assertEqual(independent_replay(hands, trace)>10, win)
            for rnd, (_t, moves, _after) in enumerate(trace):
                self.assertEqual(tuple(i for i,_ in moves),
                                 tuple(i for i,n in enumerate(SIZES[p]) if n>rnd))
            if len(trace) >= CUT[p]:
                status, worlds = classify_public(p, trace[:CUT[p]])
                self.assertIn(status, ("early_win","rank_extinct","cap_exceeded","eligible"))
                self.assertEqual(status == "rank_extinct",
                                 missing_rank_certificate(trace[CUT[p]-1][2],
                                                          trace[:CUT[p]]))
                if status in ("cap_exceeded", "eligible"):
                    self.assertGreater(worlds, 0)

    def test_reject_fabricated_or_unattributed_plays(self):
        history = tuple((1, tuple((i, 10) for i in range(6)), 1)
                        for _ in range(3))
        self.assertRaises(ValueError, classify_public, 4, history)
        bad = list(history)
        bad[0] = (1, ((0, 10),(1,10),(2,10),(3,10),(3,10),(5,10)), 1)
        self.assertRaises(ValueError, classify_public, 6, tuple(bad))

    def test_block_registration_and_full_offline_oracle(self):
        for p in (4,5,6):
            self.assertRaises(ValueError,cohort,p,STARTS[p][0]+1,2)
            self.assertRaises(ValueError,cohort,p,STARTS[p][0],251)
            result = cohort(p,STARTS[p][0],2)
            self.assertEqual(result["games"],2)
            self.assertEqual(result["physical_possible"],
                             result["actual_wins"]+result["recoverable"])


if __name__ == "__main__":
    unittest.main()
