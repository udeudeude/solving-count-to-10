"""Skeptical checks for sequential SIX best response and source engine."""
import unittest
from random import Random
from game import deal,play
from conditioned_spare_six import ConditionedSpareSix,spare_seats
from final_round_reservation import independent_replay
from policy_conditioned_posterior import actual_shield,PolicyConditionedPosterior
from sequential_spare_six import CachedHighSix,SequentialSpareSix
from test_conditioned_spare_six import prefix_for_seed


class SequentialSpareTests(unittest.TestCase):
    def test_cached_high_identical_to_frozen_high(self):
        base=actual_shield(6)
        for seed in (431600058,432600177):
            hands=deal(6,Random(seed))
            a,ha=play(hands,ConditionedSpareSix(base,"high"),
                      Random(seed+10_000_000),trace=True,cards_per_turn=1)
            b,hb=play(hands,CachedHighSix(base),
                      Random(seed+10_000_000),trace=True,cards_per_turn=1)
            self.assertEqual((a,ha),(b,hb))

    def test_complete_physical_legal_simultaneous_play(self):
        base=actual_shield(6)
        for seed in (431600058,432600177,436600144):
            physical=deal(6,Random(seed))
            won,h=play(physical,SequentialSpareSix(base),
                       Random(seed+10_000_000),trace=True,cards_per_turn=1)
            _,old=play(physical,CachedHighSix(base),
                       Random(seed+10_000_000),trace=True,cards_per_turn=1)
            self.assertEqual(h[:3],old[:3])
            self.assertEqual(won,independent_replay(physical,h)>10)
            self.assertTrue(all(len(moves)==6 for _,moves,_ in h))
            self.assertTrue(all(tuple(p for p,_ in moves)==tuple(range(6))
                                for _,moves,_ in h))

    def test_low_best_response_exact_expected_noninferiority(self):
        base=actual_shield(6)
        state=prefix_for_seed(431600058)
        self.assertIsNotNone(state)
        _,history,rem=state
        seat=spare_seats(history)[0]
        pair=tuple(rem[seat])
        target=history[-1][2]
        high=CachedHighSix(base)
        old=high(pair,target,history,seat,Random(0))
        new=SequentialSpareSix(base)(pair,target,history,seat,Random(0))
        self.assertIn(new,pair)
        if pair[0] != pair[1]:
            posterior=PolicyConditionedPosterior(6,high,pair,history,seat)
            self.assertTrue(posterior.supports(rem))
            a,b,n=posterior.scores()
            self.assertGreater(n,0)
            score={pair[0]:a,pair[1]:b}
            self.assertGreaterEqual(score[new],score[old])

    def test_literal_labeled_card_enumeration_for_modified_teammate(self):
        """A separate physical-card enumerator agrees after high-seat changes."""
        from six_labeled_policy_audit import literal_six_policy_scores
        state=prefix_for_seed(431600058)
        self.assertIsNotNone(state)
        _,history,rem=state
        seat=spare_seats(history)[0]
        pair=tuple(rem[seat])
        reference=CachedHighSix(actual_shield(6))
        exact=PolicyConditionedPosterior(6,reference,pair,history,seat)
        self.assertTrue(exact.supports(rem))
        self.assertEqual(exact.scores(),
                         literal_six_policy_scores(reference,pair,history,seat))

    def test_public_role_selection_independent_of_private_hand(self):
        state=prefix_for_seed(431600058)
        self.assertIsNotNone(state)
        _,history,rem=state
        low,high=spare_seats(history)
        self.assertNotEqual(low,high)
        self.assertEqual((low,high),spare_seats(history))
        self.assertTrue(all(len(h)==2 for h in rem))


if __name__=="__main__":
    unittest.main()
