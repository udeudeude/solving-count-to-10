"""Skeptical H450 original one-card and public-only policy tests."""
import unittest
from collections import Counter
from random import Random

from game import deal,play
from final_round_reservation import independent_replay
from h450_public_filler_bank import (
    H450Scarcity,public_budget,public_nominee,STAGE,STARTS,ROUNDS,paired)
from standard_champions import champion_standard


class H450Tests(unittest.TestCase):
    def test_source_seed_separation_and_one_card_geometry(self):
        sets=[set(range(s,s+300)) for ss in STARTS.values() for s in ss]
        self.assertEqual(len(sets),6)
        self.assertEqual(len(set.union(*sets)),1800)
        old=set(range(20407040000,20407070000))
        self.assertFalse(set.union(*sets) & old)
        for n in (4,5,6):
            h=deal(n, Random(450000+n))
            self.assertEqual(tuple(map(len,h)),
                 (8,8,7,7) if n==4 else (30//n,)*n)
            self.assertEqual(Counter(v for row in h for v in row),
                             Counter({r:3 for r in range(1,11)}))

    def test_public_budget_identity_and_no_live_oracle(self):
        for n in (4,5,6):
            for seed in range(3):
                hands=deal(n, Random(451000+n*100+seed))
                won,hist=play(hands,champion_standard(n),
                              Random(seed+10000000),trace=True,cards_per_turn=1)
                if len(hist)>STAGE[n]:
                    before=hist[STAGE[n]][0]
                    prefix=hist[:STAGE[n]]
                    b=public_budget(prefix,before,n)
                    remain=[list(h) for h in hands]
                    for _t,moves,_a in prefix:
                        for seat,v in moves:
                            remain[seat].remove(v)
                    self.assertEqual(b["obsolete"],
                      sum(v<before for h in remain for v in h))
                    self.assertEqual(b["surplus"]+b["live"],
                      sum(v>=before for h in remain for v in h))
                    self.assertTrue(0<=public_nominee(prefix,before,n)<n)
                self.assertTrue(won or len(hist)==ROUNDS[n])

    def test_frozen_policy_only_changes_one_row_and_physically_replays(self):
        for n in (4,5,6):
            for seed in range(3):
                original=deal(n,Random(452000+n*100+seed))
                results=[]
                for mode in ("nominee","broadcast"):
                    won,hist=play(original,H450Scarcity(n,mode),
                                  Random(seed+10000000),trace=True,cards_per_turn=1)
                    self.assertEqual(independent_replay(original,hist)>10,won)
                    results.append(hist)
                won,baseline=play(original,champion_standard(n),
                         Random(seed+10000000),trace=True,cards_per_turn=1)
                for hist in results:
                    self.assertEqual(hist[:STAGE[n]],baseline[:STAGE[n]])
                self.assertLessEqual(len(baseline),ROUNDS[n])

    def test_public_budget_rejects_forged_attribution(self):
        for n in (4,5,6):
            h=((1,tuple((s,1) for s in range(n-1)),1),)*STAGE[n]
            with self.assertRaises(ValueError):
                public_budget(h,1,n)

    def test_exact_paired_direction_and_zero_discordance(self):
        self.assertEqual(paired([1,0,1],[1,0,1])["exact_two_sided_p"],1.0)
        d=paired([1,1,1,1],[0,0,0,0])
        self.assertEqual(d["net"],4)
        self.assertEqual(d["exact_two_sided_p"],.125)


if __name__ == "__main__":
    unittest.main()
