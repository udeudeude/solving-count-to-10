"""Skeptical source-rule and counterfactual tests for H236."""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from h235_public_extinction_anatomy import first_fatal_public_extinction
from h236_third_last_critical_edits import (single_edit_geometry, cohort,
                                             STARTS, SIZES)
from standard_champions import champion_standard


def synthetic():
    # All unheld original ranks have already been publicly played.
    residual=((9,10,8),(9,10,7),(9,8),(8,7))
    spent=Counter({v:3 for v in range(1,11)})
    spent[7]=1
    spent[8]=spent[9]=0
    spent[10]=1
    return residual,spent


class H236Skeptic(unittest.TestCase):
    def test_triple_collision_one_culprit_can_rescue(self):
        residual,spent=synthetic()
        x=single_edit_geometry(9,residual,(9,9,9,8),spent)
        self.assertFalse(x["old_possible"])
        self.assertEqual(x["dead"],(9,))
        self.assertEqual(x["culprits"],(0,1,2))
        self.assertTrue(x["rescue"])
        self.assertTrue(all(i in x["culprits"] for i,_,_ in x["rescue"]))

    def test_outsider_change_cannot_reverse_exhausted_rank(self):
        residual,spent=synthetic()
        x=single_edit_geometry(9,residual,(9,9,9,8),spent)
        self.assertNotIn(3,{i for i,_,_ in x["rescue"]})

    def test_preexisting_extinction_is_rejected(self):
        residual,spent=synthetic()
        with self.assertRaises(ValueError):
            single_edit_geometry(6,residual,(9,9,9,8),spent)

    def test_nonexistent_card_and_inconsistent_deck_rejected(self):
        residual,spent=synthetic()
        with self.assertRaises(ValueError):
            single_edit_geometry(9,residual,(9,9,9,7),spent)
        with self.assertRaises(ValueError):
            single_edit_geometry(9,residual,(9,9,9,8),Counter())

    def test_eventual_extinction_in_all_source_failures_is_tautology(self):
        # Source runs to card exhaustion unless target advances past ten.
        for players in (4,5,6):
            policy=champion_standard(players)
            for k in range(5):
                seed=1680000000+100*players+k
                won,trace=play(deal(players,Random(seed)),policy,
                               Random(seed+10000000),trace=True,cards_per_turn=1)
                if not won:
                    self.assertEqual(sum(len(moves) for _,moves,_ in trace),30)
                    self.assertIsNotNone(first_fatal_public_extinction(trace))

    def test_original_four_five_six_one_card_audit(self):
        for players in (4,5,6):
            self.assertEqual(sum(SIZES[players]),30)
            s=cohort(players,STARTS[players][0],2,audit=2)
            self.assertEqual(s["games"],2)


if __name__=="__main__":
    unittest.main()
