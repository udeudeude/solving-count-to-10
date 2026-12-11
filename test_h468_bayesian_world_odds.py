"""H468 skeptical combinatorics: exhaustive independent miniature labelled deck."""
import unittest
from collections import Counter
from fractions import Fraction
from itertools import permutations

from h468_bayesian_world_odds import (
    rank_multiset_probability,duplicate_denominator,theorem)
from h466_indistinguishable_yield_worlds import hands_for


class H468OriginalDealerTests(unittest.TestCase):
    def test_independent_every_miniature_labelled_deck_permutation(self):
        labelled=((1,"a"),(1,"b"),(2,"a"),(2,"b"))
        events=Counter()
        for shuffle in permutations(labelled):
            ranks=tuple(card[0] for card in shuffle)
            hands=(tuple(sorted(ranks[:2])),tuple(sorted(ranks[2:])))
            events[hands]+=1
        self.assertEqual(sum(events.values()),24)
        for hands,numer in events.items():
            expected=Fraction(numer,24)
            self.assertEqual(
                rank_multiset_probability(hands,copies_per_rank=2),expected)
        self.assertEqual(sum(
            (rank_multiset_probability(h,copies_per_rank=2)
             for h in events),Fraction(0)),Fraction(1))

    def test_exact_original_four_five_six_restricted_prior_weights(self):
        expected={4:(16,32,"2","2/3","yield"),
                  5:(16,8,"1/2","1/3","target"),
                  6:(8,8,"1","1/2","tie")}
        for n in (4,5,6):
            result=theorem(n)
            dy,dt,ratio,p,choice=expected[n]
            self.assertEqual(result["denominator_yield"],dy)
            self.assertEqual(result["denominator_target"],dt)
            self.assertEqual(result["prior_ratio_yield_to_target"],ratio)
            self.assertEqual(result["restricted_world_posterior_yield"],p)
            self.assertEqual(result["conditional_best_action"],choice)
            self.assertEqual(duplicate_denominator(
                hands_for(n,"yield_wins")),dy)
            self.assertEqual(duplicate_denominator(
                hands_for(n,"target_wins")),dt)

    def test_reject_incomplete_or_inconsistent_original_decks(self):
        with self.assertRaises(ValueError):
            rank_multiset_probability(((1,1),(2,)),copies_per_rank=3)
        with self.assertRaises(ValueError):
            theorem(3)


if __name__=="__main__":
    unittest.main()
