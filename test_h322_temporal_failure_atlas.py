"""Independent skeptical controls for H322 irreversible temporal loss atlas."""
import unittest
from collections import Counter
from random import Random

from game import deal, play, lowest
from h322_temporal_failure_atlas import (
    STARTS, CUTOFF, GAMES, SIZES, first_fatal, examine, at_round, death_by,
    cohort,
)


class Skeptic(unittest.TestCase):
    def test_exact_physical_rank_fatal_examples(self):
        spent=Counter({1:3})
        self.assertEqual(first_fatal(spent,1,Counter({1:3})),
                         (1,"three_together"))
        self.assertIsNone(first_fatal(spent,2,Counter({1:3})))
        self.assertEqual(first_fatal(Counter({2:3}),2,Counter({2:2})),
                         (2,"two_together"))
        self.assertEqual(first_fatal(Counter({7:3}),7,Counter({7:1})),
                         (7,"one_last"))
        self.assertIsNone(first_fatal(Counter({9:3}),11,Counter({9:3})))
        self.assertIsNone(first_fatal(Counter({10:2}),10,Counter({10:1})))

    def test_symmetric_replay_uses_original_unequal_hands(self):
        for players in (4,5,6):
            for seed in range(12):
                hands=deal(players,Random(3420000000+100*players+seed))
                saved=tuple(tuple(h) for h in hands)
                self.assertEqual(tuple(map(len,hands)),SIZES[players])
                won,hist=play(hands,lowest,Random(100+seed),
                              trace=True,cards_per_turn=1)
                info=examine(hands,hist,won)
                self.assertEqual(info["win"],won)
                self.assertEqual(saved,tuple(tuple(h) for h in hands))
                self.assertEqual(info["afters"],tuple(h[2] for h in hist))
                for r in range(1,CUTOFF[players]+1):
                    self.assertTrue(1<=at_round(info,r)<=11)
                if not won:
                    self.assertIsNotNone(info["death"])

    def test_rejects_impossible_attribution_and_miscount(self):
        hands=deal(4,Random(742091))
        won,hist=play(hands,lowest,trace=True,cards_per_turn=1)
        bad=list(hist)
        first=list(bad[0][1])
        first[0]=(0,11)
        bad[0]=(bad[0][0],tuple(first),bad[0][2])
        with self.assertRaises(AssertionError):
            examine(hands,tuple(bad),won)
        bad=list(hist)
        bad[0]=(99,bad[0][1],bad[0][2])
        with self.assertRaises(AssertionError):
            examine(hands,tuple(bad),won)

    def test_frozen_full_games_each_player_count(self):
        for p in (4,5,6):
            result=cohort(p,STARTS[p][0],2)
            self.assertEqual(result["games"],2)
            self.assertTrue(result["original_physical_replay_all_games"])
            for label,counts in result["counts"].items():
                self.assertTrue(0<=counts.get("wins",0)<=2,label)
                self.assertEqual(
                    counts.get("wins",0) +
                    sum(v for k,v in counts.items() if k.startswith("first_doom_round_")),
                    2,
                )
            for mode,counts in result["paired"].items():
                self.assertEqual(
                    counts.get("first_ahead",0)+
                    counts.get("first_behind",0)+
                    counts.get("first_tied",0),
                    2,
                )


if __name__=="__main__":
    unittest.main()
