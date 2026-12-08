"""H264 promotion audit: current FOUR champion is untouched-confirmed H262."""
import unittest
from random import Random
from collections import Counter

from game import deal,play
from standard_champions import champion_standard,CHAMPION_EVIDENCE
from final_round_reservation import independent_replay
from h262_public_ten_mutex import H262CoherentFour
from h263_h262_untouched_holdout import assert_source_frozen


class H264ChampionPromotionSkeptics(unittest.TestCase):
    def test_promoted_four_and_frozen_explicit_previous_champion(self):
        self.assertIsInstance(champion_standard(4),H262CoherentFour)
        self.assertIn("H263",CHAMPION_EVIDENCE[4][0])
        self.assertIn("47995756727",CHAMPION_EVIDENCE[4][1])
        self.assertEqual(len(CHAMPION_EVIDENCE),3)
        self.assertEqual(assert_source_frozen(),"013a5878f66af77263f7c8f1bac472be0e7b2c9b")

    def test_original_unequal_four_physical_and_independent_replay(self):
        for seed in (1821400011,1821400012,1821400013):
            hands=deal(4,Random(seed))
            self.assertEqual(tuple(map(len,hands)),(8,8,7,7))
            self.assertEqual(Counter(v for hand in hands for v in hand),
                             Counter({v:3 for v in range(1,11)}))
            win,history=play(hands,champion_standard(4),
                             Random(seed+10_000_000),trace=True,cards_per_turn=1)
            self.assertEqual(independent_replay(hands,history)>10,win)
            for i,(_,actions,_) in enumerate(history):
                active=tuple(s for s,h in enumerate(hands) if len(h)>i)
                self.assertEqual(tuple(s for s,_ in actions),active)


if __name__=="__main__":
    unittest.main()
