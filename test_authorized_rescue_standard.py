"""Falsify public-vacancy inference against real hands ONLY in test auditor."""
import unittest
from random import Random
from collections import Counter
from game import deal,play
from authorized_rescue_standard import (history_absences,candidates,AuthorizedRescue)
from five_exact import five_champion
from evolved_codebook import BookSix
from final_round_reservation import independent_replay

class VacancyTests(unittest.TestCase):
    def test_all_public_absence_claims_really_absent(self):
        for n in (5,6):
            base=five_champion() if n==5 else BookSix()
            for seed in range(16500,16620):
                hands=deal(n,Random(seed))
                _,trace=play(hands,base,trace=True,cards_per_turn=1)
                remaining=[list(h) for h in hands]
                for r in range(len(trace)+1):
                    prefix=trace[:r]
                    claims=history_absences(base,prefix,n)
                    for p in range(n):
                        self.assertFalse(set(remaining[p]) & claims[p],
                                         (n,seed,p,r,remaining[p],claims[p]))
                    if r<len(trace):
                        for p,v in trace[r][1]:
                            remaining[p].remove(v)

    def test_live_policies_one_card_and_public_replay(self):
        for n in (5,6):
            for seed in range(20,52):
                hands=deal(n,Random(seed))
                for name,p in candidates(n).items():
                    won,history=play(hands,p,trace=True,cards_per_turn=1)
                    self.assertEqual(independent_replay(hands,history)>10,won,
                                     (n,seed,name))
                    self.assertTrue(all(len(choices)==n for _,choices,_ in history))

    def test_no_opening_signal_no_change(self):
        for n in (5,6):
            baseline=five_champion() if n==5 else BookSix()
            hands=deal(n,Random(471))
            for p in candidates(n).values():
                for player,h in enumerate(hands):
                    self.assertEqual(p(h,1,(),player,Random(0)),
                                     baseline(h,1,(),player,Random(0)))

    def test_unknown_triggers_rejected(self):
        for n in (5,6):
            with self.assertRaises(ValueError):
                AuthorizedRescue(n,"private_peek")
            with self.assertRaises(ValueError):
                AuthorizedRescue(n,"stalled",3)

if __name__=="__main__":
    unittest.main()
