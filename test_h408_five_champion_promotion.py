"""H408 independent FIVE champion promotion original physical and archive checks."""
import unittest,json
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from standard_champions import champion_standard,pre_h408_five,CHAMPION_EVIDENCE
from h216_five_portfolio import H216FivePortfolio
from h398_five_shadow_insurance import H398ShadowFive
from h407_independent_h403_virgin_audit import ARCHIVE,verify

class H408Tests(unittest.TestCase):
    def test_independent_virgin_archive_qualifies_selected_champion(self):
        result=verify(json.loads(ARCHIVE.read_text()))
        self.assertEqual(result["chosen_qualified_candidate"],"H398_shadow")
        self.assertEqual(result["wins"],
                         {"H216":3083,"H396_bayes":3148,"H398_shadow":3145})
        self.assertEqual(result["H398_vs_H216"]["regressions"],0)
    def test_named_frozen_pre_promotion_comparator(self):
        self.assertIsInstance(champion_standard(5),H398ShadowFive)
        self.assertIsInstance(pre_h408_five(),H216FivePortfolio)
        self.assertIn("H407",CHAMPION_EVIDENCE[5][0])
    def test_fresh_policy_each_real_original_game(self):
        for seed in (20404400044,20404460263,20404401135):
            physical=deal(5,Random(seed))
            old,h0=play(physical,pre_h408_five(),Random(seed+10000000),
                        cards_per_turn=1,trace=True)
            new,h1=play(physical,champion_standard(5),
                        Random(seed+10000000),cards_per_turn=1,trace=True)
            self.assertEqual(independent_replay(physical,h0)>10,old)
            self.assertEqual(independent_replay(physical,h1)>10,new)
            self.assertFalse(old and not new)
            self.assertLessEqual(len(h0),6)
            self.assertLessEqual(len(h1),6)
    def test_two_victory_rescue_witnesses(self):
        for seed in (20404400044,20404460263):
            physical=deal(5,Random(seed))
            self.assertFalse(play(physical,pre_h408_five(),
                            Random(seed+10000000),cards_per_turn=1))
            self.assertTrue(play(physical,champion_standard(5),
                            Random(seed+10000000),cards_per_turn=1))
if __name__=="__main__":unittest.main()
