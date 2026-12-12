"""H549 skeptical structural and original-deal tests."""
import unittest
from h549_h546_survival_to_victory import (
    analyze, first_publicly_irreparable_round, opening_category
)

class H549Tests(unittest.TestCase):
    def test_triple_exhaustion_relevant_only_when_rank_still_needed(self):
        triple=((1,((0,5),(1,5),(2,5),(3,2),(4,8),(5,9)),1),)
        self.assertEqual(first_publicly_irreparable_round(triple),1)
        # Same physical rank becomes safely irrelevant once count has advanced past it.
        obsolete=((6,((0,5),(1,5),(2,5),(3,2),(4,8),(5,9)),6),)
        self.assertIsNone(first_publicly_irreparable_round(obsolete))
        late=((1,((0,1),(1,2)),3),
              (3,((0,4),(1,4),(2,4)),3))
        self.assertEqual(first_publicly_irreparable_round(late),2)

    def test_group_classification(self):
        fatal=((1,((0,5),(1,5),(2,5)),1),)
        live=((1,((0,4),(1,2),(2,9)),1),)
        self.assertEqual(opening_category(fatal,live),"avoided_first_row_death")
        self.assertEqual(opening_category(live,fatal),"introduced_first_row_death")
        self.assertEqual(opening_category(fatal,fatal),"both_first_row_dead")
        self.assertEqual(opening_category(live,live),"both_first_row_alive")

    def test_real_seed_reproduces_archival_winners(self):
        r=analyze(20412160000,games=1)
        self.assertEqual(r["games"],1)
        self.assertTrue(r["source_full_game_winner_bits_replayed"])
        self.assertEqual(sum(x.get("games",0) for x in r["matched_opening_groups"].values()),1)

if __name__=="__main__":unittest.main()
