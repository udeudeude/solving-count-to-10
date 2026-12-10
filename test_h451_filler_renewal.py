"""Skeptical H451 independent original full-deck renewal verification."""
import unittest
from collections import Counter
from random import Random

from game import deal,play,random_policy
from standard_champions import champion_standard
from final_round_reservation import independent_replay
from h451_filler_renewal import public_obsolete,renewal_step,audit_history


class H451Tests(unittest.TestCase):
    def test_constructed_zero_to_two_obsolete_bank(self):
        for n in (4,5,6):
            row=(1,tuple((s, [1,4,5,6,7,8][s]) for s in range(n)),2)
            a=renewal_step((),row,n)
            self.assertEqual((a["previous"],a["spent"],a["harvested"],
                              a["next"]), (0,0,2,2))

    def test_all_original_deck_random_games_and_physical_hand_consistency(self):
        for n in (4,5,6):
            for i in range(140):
                seed=451000000+n*1000+i
                original=deal(n,Random(seed))
                won,history=play(original,random_policy,Random(seed+10000000),
                                 cards_per_turn=1,trace=True)
                self.assertEqual((independent_replay(original,history)>10),won)
                self.assertEqual(len(history)<=({4:7,5:6,6:5}[n]),True)
                rows=audit_history(history,n)
                self.assertEqual(len(rows),len(history))
                remain=[list(h) for h in original]
                self.assertEqual(public_obsolete(()),0)
                for i,row in enumerate(history):
                    for seat,v in row[1]:
                        remain[seat].remove(v)
                    actual=sum(v<row[2] for h in remain for v in h)
                    self.assertEqual(rows[i]["next"],actual)
                if n==4 and not won:
                    self.assertEqual(len(history),7)
                    self.assertEqual(sum(map(len,remain)),2)

    def test_qualified_champion_physical_original_traces(self):
        for n in (4,5,6):
            for i in range(12):
                seed=451100000+n*1000+i
                original=deal(n,Random(seed))
                won,history=play(original,champion_standard(n),
                                 Random(seed+10000000),cards_per_turn=1,
                                 trace=True)
                self.assertEqual(independent_replay(original,history)>10,won)
                rows=audit_history(history,n)
                self.assertEqual(sum(x["harvested"] for x in rows)
                                 -sum(x["spent"] for x in rows),
                                 rows[-1]["next"] if rows else 0)
                self.assertEqual(all(0<=x["harvested"]<=2*x["progressed"]
                                     for x in rows),True)

    def test_reject_corrupt_rows_and_missing_attribution(self):
        fake=(1,tuple((s,1) for s in range(5)),2)
        with self.assertRaises(ValueError):
            renewal_step((),fake,5)
        missing=(1,tuple((s,s+1) for s in range(4)),2)
        with self.assertRaises(ValueError):
            renewal_step((),missing,5)
        impossible=(1,tuple((s,s+1) for s in range(5)),3)
        with self.assertRaises(ValueError):
            renewal_step((),impossible,5)
        with self.assertRaises(ValueError):
            renewal_step((),(1,tuple((s,1) for s in range(6)),1),6)


if __name__=="__main__":
    unittest.main()
