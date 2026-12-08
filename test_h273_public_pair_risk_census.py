"""Independent tests of public-only H273 protocol and target-copy labels."""
import unittest
from itertools import combinations
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from h266_public_nominator_census import CUT,SIZES,eligible
from h272_two_seat_risk_geometry import CAPS,geometry
from standard_champions import champion_standard
from h273_public_pair_risk_census import (MODES,SEEDS,GAMES,
                                           public_pairs,local_outcome,audit)


class H273Skeptical(unittest.TestCase):
    def test_exhaustive_target_pair_labels_match_independent_geometry(self):
        for players,caps in CAPS.items():
            slots=[s for s,c in enumerate(caps) for _ in range(c)]
            for appointed in combinations(range(players),2):
                measured={"unique":0,"collision":0,"silent":0}
                for a,b in combinations(range(len(slots)),2):
                    hands=[[2]*size for size in caps]
                    hands[slots[a]][slots[:a].count(slots[a])]=9
                    hands[slots[b]][slots[:b].count(slots[b])]=9
                    measured[local_outcome(hands,9,appointed)]+=1
                self.assertEqual(measured,geometry(players,appointed)["counts"])

    def test_all_public_proposals_distinct_and_reproducible(self):
        for players in (4,5,6):
            found=0
            for k in range(100):
                seed=1953500000+1000*players+k
                hands=deal(players,Random(seed))
                won,trace=play(hands,champion_standard(players),
                               Random(seed+10000000),trace=True,cards_per_turn=1)
                self.assertEqual((independent_replay(hands,trace)>10),won)
                self.assertEqual(tuple(map(len,hands)),SIZES[players])
                x=audit(players,hands,trace,won)
                if not eligible(players,trace):
                    self.assertIsNone(x)
                    continue
                found+=1
                target=trace[CUT[players]][0]
                prefix=trace[:CUT[players]]
                before=public_pairs(players,target,prefix)
                self.assertEqual(tuple(before),MODES)
                self.assertEqual(before,public_pairs(players,target,list(prefix)))
                for a,b in before.values():
                    self.assertNotEqual(a,b)
                    self.assertTrue(0<=a<players and 0<=b<players)
                self.assertIsNotNone(x)
                self.assertEqual(len(x["outcomes"]),len(MODES))
            self.assertGreater(found,0)

    def test_only_new_disjoint_original_seeds(self):
        for p in (4,5,6):
            self.assertEqual(len(SEEDS[p]),2)
            self.assertTrue(all(s>=1951000000 for s in SEEDS[p]))
            self.assertTrue(all(GAMES[p]<1000 for _ in (0,)))
            self.assertTrue(SEEDS[p][1]-SEEDS[p][0]>GAMES[p])

if __name__=="__main__":
    unittest.main()
