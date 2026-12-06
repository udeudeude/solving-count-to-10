"""Independent full original-game check of H185 rank-one deadline theorem."""
import unittest
from random import Random
from game import deal,play
from h183_role_charter_standard import RoleCharter
from h185_rank_one_deadline_standard import (SIZES,CUT,EXPECTED,
    first_success_round,exact_distribution)


class H185Tests(unittest.TestCase):
    def test_all_4060_rank_one_placements(self):
        for p in (4,5,6):
            self.assertEqual(exact_distribution(p),EXPECTED[p])
            self.assertLessEqual(len(EXPECTED[p]),4)

    def test_original_game_matches_projected_deadline(self):
        for p in (4,5,6):
            rule=RoleCharter(p,"rotating_certificate")
            for k in range(50):
                hands=deal(p,Random(1001800000+1000*p+k))
                self.assertEqual(tuple(map(len,hands)),SIZES[p])
                rank_owners=tuple(s for s,h in enumerate(hands) for v in h if v==1)
                expected=first_success_round(p,rank_owners)
                _won,public=play(hands,rule,Random(0),cards_per_turn=1,trace=True)
                actual=next(r for r,(before,_moves,after) in enumerate(public,1)
                            if before==1 and after>1)
                self.assertEqual(actual,expected)
                self.assertLessEqual(actual,4 if p!=5 else 3)


if __name__=="__main__":unittest.main()
