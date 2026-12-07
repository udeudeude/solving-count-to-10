"""Independent H207 original one-card rules, calibration and seed checks."""
import unittest
from collections import Counter
from random import Random

from game import deal,play
from final_round_reservation import independent_replay
from h186_count_certificate_standard import SIZES
from h205_coherent_passive_six import H205CoherentPassiveSix
from h207_six_confirmation import SEEDS,COUNT,NAMES,exact_paired_p,cohort


class H207Skeptic(unittest.TestCase):
    def test_frozen_seed_and_paired_precommit(self):
        self.assertEqual(SEEDS,(1225600000,1226600000))
        self.assertEqual(COUNT,2000)
        self.assertEqual(NAMES,("champion","trained","highest"))
        self.assertEqual(exact_paired_p(0,0),1)
        self.assertAlmostEqual(exact_paired_p(0,5),.0625)
        self.assertEqual(exact_paired_p(4,4),1)
        with self.assertRaises(ValueError):cohort(100,2,0)
        with self.assertRaises(ValueError):cohort(SEEDS[0],1,0)

    def test_original_four_five_six_and_public_simultaneous_rounds(self):
        for players in (4,5,6):
            for k in range(4):
                physical=deal(players,Random(1225400000+players*100+k))
                self.assertEqual(tuple(map(len,physical)),SIZES[players])
                self.assertEqual(Counter(v for h in physical for v in h),
                                 Counter({v:3 for v in range(1,11)}))
                won,history=play(physical,lambda h,t,hi,p,r:min(h),
                                 trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(physical,history)>10,won)
                for rnd,(_before,moves,_after) in enumerate(history):
                    self.assertEqual(tuple(s for s,_ in moves),tuple(
                        s for s,h in enumerate(physical) if len(h)>rnd))

    def test_existing_h205_policies_and_tiny_original_holdout(self):
        for mode in ("trained","highest"):
            self.assertEqual(H205CoherentPassiveSix(mode).mode,mode)
        outcomes=cohort(SEEDS[0],2,audit=2)
        for key in NAMES:
            self.assertEqual(len(outcomes[key]),2)


if __name__=="__main__":unittest.main()
