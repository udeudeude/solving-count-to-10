"""Independent skeptical checks of H241, including source-engine replay."""
import unittest
from fractions import Fraction
from random import Random

from h241_posterior_obstruction import (PREFIX,SIZES,counterfactual,
    conditioned_worlds,exact_conditional,original_weight)
from h240_indistinguishable_original_worlds import (
    WORLDS, PreagreedNoLeakPolicy)
from game import play
from final_round_reservation import independent_replay

PROBABILITIES = {4: Fraction(27,33888869300),
                 5: Fraction(25568217,2115546554921800),
                 6: Fraction(58620351,6769748975749760)}

EXPECTED = {
    4: (12,5117580,2073276,3044304),
    5: (2520,16568204616,4285540224,12282664392),
    6: (63000,769216245822,164825048340,604391197482),
}

class H241Tests(unittest.TestCase):
    def test_full_enumeration_and_integer_original_deal_posterior(self):
        for players,(worlds,mass,win9,win10) in EXPECTED.items():
            z=exact_conditional(players)
            self.assertEqual((z['worlds'],z['mass'],z['win9'],z['win10']),
                             (worlds,mass,win9,win10))
            self.assertEqual(z['oracle'],mass)
            self.assertEqual(Fraction(z['selection_probability']),
                             PROBABILITIES[players])
            self.assertLess(z['selection_probability_decimal'], 1e-7)
            self.assertEqual(z['Bayes_action'],10)
            self.assertGreater(z['perfect_information_gain'],.20)
            self.assertLess(z['perfect_information_gain'],.41)
            self.assertEqual(z['types']['(0, 0)']['mass'],0)
            self.assertEqual(z['types']['(1, 1)']['mass'],0)

    def test_original_opposed_worlds_both_in_conditioned_support(self):
        for n in (4,5,6):
            possibilities=set(conditioned_worlds(n))
            for name,expected in (('A',(0,1)),('B',(1,0))):
                own=tuple(tuple(sorted(h)) for h in WORLDS[n][name])
                self.assertIn(own,possibilities)
                self.assertEqual(tuple(int(counterfactual(x,own)) for x in (9,10)),expected)
                self.assertGreater(original_weight(PREFIX[n],own),0)

    def test_actual_engine_sample_and_no_hidden_hand_policy(self):
        for n in (4,5,6):
            # Deterministic systematic sampling across the entire exact support.
            worlds=list(conditioned_worlds(n))
            sampled=[worlds[i] for i in range(0,len(worlds),max(1,len(worlds)//16))]
            for residual in sampled:
                full=[list(row[s] for row in PREFIX[n])+list(residual[s])
                      for s in range(n)]
                self.assertEqual(tuple(map(len,full)),SIZES[n])
                for card in (9,10):
                    outcome,trace=play(full,PreagreedNoLeakPolicy(n,card),
                                       Random(241000+n),trace=True,cards_per_turn=1)
                    self.assertEqual(outcome,counterfactual(card,residual))
                    self.assertEqual(independent_replay(full,trace)>10,outcome)
                    self.assertEqual(tuple(tuple(v for _,v in entry[1])
                                           for entry in trace[:len(PREFIX[n])]),PREFIX[n])
                    for r,(_,moves,_) in enumerate(trace):
                        self.assertEqual(tuple(s for s,_ in moves),
                          tuple(s for s,sz in enumerate(SIZES[n]) if r<sz))

    def test_conventions_not_universal_population_bound(self):
        for n in (4,5,6):
            z=exact_conditional(n)
            self.assertEqual(z['win9']+z['win10'],z['mass'])
            # This is ONE selected information set under a SCRIPTED
            # other-seat policy, not optimized H220/H216/H196 play.
            self.assertEqual(z['types']['(1, 0)']['mass']+z['types']['(0, 1)']['mass'],z['mass'])

if __name__=='__main__':
    unittest.main()
