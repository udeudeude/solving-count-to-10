"""H235 independent skeptical tests for public-first-extinction anatomy."""
import unittest

from h235_public_extinction_anatomy import (
    STARTS, COUNT, cohort, first_fatal_public_extinction,
)


class FirstDeathTests(unittest.TestCase):
    def test_same_round_triple_future_rank_is_irrecoverably_dead(self):
        public=((1,((0,1),(1,8),(2,8),(3,8)),2),)
        event=first_fatal_public_extinction(public)
        self.assertEqual((event["first_round"],event["rank"],
                          event["pattern"],event["copies_this_round"]),
                         (1,8,(3,),3))
        self.assertTrue(event["simultaneous_collision"])

    def test_one_then_two_copies_same_round(self):
        public=(
            (1,((0,1),(1,8),(2,4),(3,5)),2),
            (2,((0,2),(1,8),(2,8),(3,6)),3))
        event=first_fatal_public_extinction(public)
        self.assertEqual((event["rank"],event["pattern"],event["spent_prior"]),
                         (8,(1,2),1))

    def test_sequential_singletons_are_not_same_round_collision(self):
        public=(
            (1,((0,1),(1,8),(2,4),(3,4)),2),
            (2,((0,2),(1,8),(2,5),(3,6)),3),
            (3,((0,3),(1,8),(2,7),(3,9)),4),
        )
        event=first_fatal_public_extinction(public)
        self.assertEqual((event["rank"],event["pattern"]), (8,(1,1,1)))
        self.assertFalse(event["simultaneous_collision"])

    def test_earliest_fatal_round_and_lowest_rank_tie(self):
        public=((1,((0,1),(1,8),(2,8),(3,8),
                     (4,9),(5,9),(6,9)),2),)
        event=first_fatal_public_extinction(public)
        self.assertEqual((event["rank"],event["all_newly_dead"],
                          event["count_newly_dead"]),(8,(8,9),2))

    def test_last_unique_copy_can_die_before_its_count_is_reached(self):
        public=(
            (1,((0,1),(1,3),(2,3),(3,4)),2),
            (2,((0,7),(1,3),(2,4),(3,5)),2),
        )
        # 3 exhausted in round two while target remains 2:
        # The two copies played together in round one were not counted.
        event=first_fatal_public_extinction(public)
        self.assertEqual(event["rank"],3)
        self.assertEqual(event["distance_from_frontier"],0)

    def test_successful_count_has_no_public_fatal_rank(self):
        public=(
            (1,tuple(enumerate(range(1,7))),7),
            (7,tuple(enumerate(range(7,11))),11),
        )
        self.assertIsNone(first_fatal_public_extinction(public))

    def test_no_extinction_can_still_fail_by_running_out_of_turns(self):
        public=((1,((0,1),(1,2),(2,3),(3,4)),5),)
        self.assertIsNone(first_fatal_public_extinction(public))

    def test_illegal_attribution_count_and_cards_raise(self):
        invalid=(
            ((1,((0,1),(0,8)),2),),
            ((1,((0,2),(1,8)),2),),
            ((1,((0,1),(1,0)),2),),
            ((1,((0,1),(1,8),(2,8),(3,8),(4,8)),2),),
        )
        for case in invalid:
            with self.subTest(case=case),self.assertRaises(ValueError):
                first_fatal_public_extinction(case)

    def test_rise_beyond_11_prohibits_continued_play(self):
        public=(
            (1,tuple(enumerate(range(1,7))),7),
            (7,tuple(enumerate(range(7,11))),11),
            (11,((0,1),),11))
        with self.assertRaises(ValueError):
            first_fatal_public_extinction(public)

    def test_original_four_five_six_rules_and_new_frozen_seed_smoke(self):
        for n in (4,5,6):
            data=cohort(n,STARTS[n][0],2,audit=2)
            self.assertEqual(data["games"],2)
            self.assertEqual(data["actual_wins"],data["victories"])
            self.assertGreaterEqual(COUNT[n],2)


if __name__ == "__main__":
    unittest.main()
