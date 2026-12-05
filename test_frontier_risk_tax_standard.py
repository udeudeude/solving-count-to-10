"""Skeptical H97 legality, unchanged earlier rounds, and posterior failure handling."""
import unittest
from random import Random
from game import deal,play
from standard_champions import champion_standard, pre_h97_four
from final_round_reservation import independent_replay
from frontier_risk_tax_standard import FrontierRiskTax,cohort
from terminal_cut_balance_standard import CUT_ROUNDS

class RiskTaxTests(unittest.TestCase):
    def test_physical_one_card_predeal_protocol(self):
        for players in (4,5,6):
            for seed in range(2):
                initial=deal(players,Random(629000000+players*100+seed))
                base=pre_h97_four() if players==4 else champion_standard(players)
                old,oldhist=play(initial,base,Random(seed+10_000_000),
                                 trace=True,cards_per_turn=1)
                for gap in (0,1,2,4):
                    for preference in ("obsolete","frontier"):
                        new=FrontierRiskTax(players,base,gap,preference)
                        won,hist=play(initial,new,Random(seed+10_000_000),
                                      trace=True,cards_per_turn=1)
                        self.assertEqual((independent_replay(initial,hist)>10),won)
                        self.assertEqual(oldhist[:CUT_ROUNDS[players]-1],
                                         hist[:CUT_ROUNDS[players]-1])
                        for r,(_before,moves,_after) in enumerate(hist):
                            expected=tuple(p for p,hand in enumerate(initial)
                                           if len(hand)>r)
                            self.assertEqual(tuple(p for p,_v in moves),expected)
    def test_bad_configuration_rejected(self):
        with self.assertRaises(ValueError):
            FrontierRiskTax(3,None)
        with self.assertRaises(ValueError):
            FrontierRiskTax(6,None,7)
    def test_small_paired_development(self):
        for players in (4,5,6):
            result=cohort(players,630000000+players*1000,6,audit=6)
            self.assertEqual(len(result),5)
            self.assertTrue(all(len(x)==6 for x in result.values()))

if __name__=="__main__":
    unittest.main()
