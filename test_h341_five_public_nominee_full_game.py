"""Independent skepticism H341 original physical FIVE public-private protocol."""
import unittest
from random import Random
from collections import Counter
from game import deal,play
from exact_belief import prior_play_compatible
from final_round_reservation import independent_replay
from h333_public_nominee_census import first_public,public_owner
from h341_five_public_nominee_full_game import (
    frozen_table,H341Opening,H341CoherentFive,plan,cohort,STARTS,N,
)

class H341Tests(unittest.TestCase):
    def test_trained_separately_and_election_legal_from_only_public(self):
        t=frozen_table()
        self.assertEqual(t["n"],5)
        self.assertEqual(t["trained_deals"],20000)
        changed=0
        for i in range(90):
            seed=11410000000+i
            original=deal(5,Random(seed))
            p=first_public(original,seed)
            if p[2]>10:continue
            if Counter(v for _,v in p[1])[p[2]]:continue
            a=public_owner(p,5,t,"public_card")
            b=public_owner(p,5,t,"seat_prior")
            self.assertIn(a,range(5))
            self.assertEqual(a,public_owner(tuple(p),5,t,"public_card"))
            changed+=int(a!=b)
        self.assertGreater(changed,0)

    def test_true_new_original_physical_deal_and_original_posterior(self):
        eligible=0
        for i in range(9):
            seed=11411000000+i
            physical=deal(5,Random(seed))
            won,trace=play(physical,H341CoherentFive("public_card"),
                           Random(seed+10000000),cards_per_turn=1,trace=True)
            self.assertEqual((independent_replay(physical,trace)>10),won)
            self.assertLessEqual(len(trace),6)
            self.assertTrue(all(tuple(s for s,_ in moves)==(0,1,2,3,4)
                                for _,moves,_ in trace))
            if len(trace)<=4:continue
            eligible+=1
            public=trace[:4]
            tab,mass,stats=plan(public,"public_card")
            if not tab:continue
            remaining=[list(h) for h in physical]
            for _before,moves,_after in public:
                for seat,v in moves:remaining[seat].remove(v)
            for seat,hand in enumerate(remaining):
                own=tuple(sorted(hand))
                self.assertTrue(prior_play_compatible(H341Opening("public_card"),
                                                      own,public,seat))
                self.assertIn(own,tab[seat])
                self.assertIn(tab[seat][own],own)
                self.assertEqual(dict(trace[4][1])[seat],tab[seat][own])
        self.assertGreater(eligible,0)

    def test_guardrails_for_unregistered_sources_and_modes(self):
        with self.assertRaises(ValueError): H341Opening("oracle")
        with self.assertRaises(ValueError): plan((),"public_card")
        for start in STARTS:
            with self.assertRaises(ValueError):cohort(start+1,2)
            with self.assertRaises(ValueError):cohort(start,N+1)

if __name__=="__main__":unittest.main()
