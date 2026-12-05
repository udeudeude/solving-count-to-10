"""H98 skepticism: multiplicities, permutation equivariance and source replay."""
import unittest
from random import Random
from game import deal, play
from last_opening_rescue_standard import evaluate_replacement
from rescuer_set_geometry_standard import all_single_rescuers, score_support, cohort
from standard_champions import champion_standard
from terminal_cut_balance_standard import CUT_ROUNDS, state_from_prefix


class RescuerSetTests(unittest.TestCase):
    def test_multiple_rescuers_defeat_first_index_credit(self):
        # A valid residual-pair scenario, target 10. Either seat may replace
        # a harmless card with 10. A third player must NOT be credited.
        pre = ((10,1),(10,2),(3,4),(5,6),(7,8))
        old = (1,2,3,5,7)
        self.assertFalse(evaluate_replacement(pre,10,old))
        full = all_single_rescuers(pre,10,old)
        self.assertEqual(full,{0:(10,),1:(10,)})
        score = score_support(full,5)
        self.assertEqual(score["first_witness_0"],1)
        self.assertEqual(score["first_witness_1"],0)
        self.assertEqual(score["fair_credit_60ths_0"],30)
        self.assertEqual(score["fair_credit_60ths_1"],30)
        self.assertEqual(score["total_winning_substitutions"],2)
    def test_relabeling_preserves_support_not_lexicographic_first(self):
        pre = ((10,1),(10,2),(3,4),(5,6),(7,8))
        old = (1,2,3,5,7)
        # Permutation moves original rescuers to seats 3 and 4.
        order=(2,3,4,0,1)
        swapped=all_single_rescuers(tuple(pre[i] for i in order),10,
                                    tuple(old[i] for i in order))
        self.assertEqual(swapped,{3:(10,),4:(10,)})
        self.assertEqual(sum(score_support(swapped,5)[
            "fair_credit_60ths_"+str(p)] for p in range(5)),60)
        self.assertEqual(score_support(swapped,5)["first_witness_3"],1)
    def test_no_rescue_when_already_winning(self):
        pre=((10,1),(2,3),(4,5),(6,7),(8,9))
        self.assertEqual(all_single_rescuers(pre,10,(10,2,4,6,8)),{})
    def test_original_engine_one_card_and_unequal_hands(self):
        for players in (4,5,6):
            hands=deal(players,Random(660000000+players))
            won,hist=play(hands,champion_standard(players),
                          Random(players+10000000),trace=True,
                          cards_per_turn=1)
            self.assertGreaterEqual(len(hist),1)
            if not won:
                pre,target=state_from_prefix(hands,hist[:CUT_ROUNDS[players]-1])
                old=tuple(v for _,v in hist[CUT_ROUNDS[players]-1][1])
                support=all_single_rescuers(pre,target,old)
                for seat,alts in support.items():
                    for val in alts:
                        trial=list(old);trial[seat]=val
                        self.assertTrue(evaluate_replacement(pre,target,trial))
    def test_small_primary_development_replays(self):
        for players in (4,5,6):
            counts,_=cohort(players,665000000+1000*players,2,audit=2)
            self.assertEqual(counts["deals"],2)


if __name__=="__main__":
    unittest.main()
