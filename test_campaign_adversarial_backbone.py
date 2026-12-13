"""Skeptical checks for outcome-gated H579 mandatory-filler adversarial search."""
import unittest
from collections import Counter
from campaign_adversarial_backbone import (
    FIVE_STRESS_WITNESS, cut_timetables, representatives,
    first_cut_counts, first_success_index, physical, stress_search,
    admissible_independently, original_deal)
from h579_balanced_backbone import (
    construct, admissible as h579_admissible,
    possible_representatives, cuts_for, times_for_cuts, verify)


class CampaignBackboneTests(unittest.TestCase):
    def test_original_full_deck_and_legal_horizons(self):
        self.assertTrue(physical(FIVE_STRESS_WITNESS))
        for n in (4, 5):
            hands = original_deal(n, 20579056682)
            self.assertTrue(physical(hands))
            self.assertEqual(len(cut_timetables(n)), 84 if n == 4 else 126)

    def test_independent_H579_equality_for_full_witness(self):
        hands = FIVE_STRESS_WITNESS
        self.assertEqual(list(representatives(hands, 5)),
                         list(possible_representatives(hands))[:5])
        times_reference = tuple(times_for_cuts(cs) for cs in cuts_for(5))
        self.assertEqual(cut_timetables(5), times_reference)
        for owner in list(representatives(hands, 5)):
            for times in cut_timetables(5):
                self.assertEqual(admissible_independently(hands, owner, times),
                                 h579_admissible(hands, owner, times))
        self.assertEqual(first_cut_counts(hands, 3), [0, 0, 0])
        self.assertEqual(first_success_index(hands, 1000), 4)
        certified = construct(hands)
        self.assertIsNotNone(certified)
        self.assertEqual(certified['assignments_checked'], 4)
        self.assertEqual(len(certified['rows']), 6)
        self.assertTrue(verify(hands, certified['rows'],
                               certified['assigned'], certified['times']))
        # An independent oracle verifies public target and all original cards,
        # using the complete six-row schedule; this is not a private strategy.
        from omniscient_oracle import independent_replay
        self.assertEqual(independent_replay(hands, certified['rows']), 11)

    def test_reproduces_adversarial_original_witness(self):
        output = stress_search(5, 20579056682, 4000)
        self.assertEqual(output['best_cut_energy'], 0)
        self.assertEqual(output['first_three_valid_cut_counts'], (0, 0, 0))
        self.assertEqual(output['first_h579_certifying_representative_index'], 4)
        self.assertEqual(output['deal'], FIVE_STRESS_WITNESS)
        self.assertTrue(physical(output['deal']))


if __name__ == '__main__':
    unittest.main()
