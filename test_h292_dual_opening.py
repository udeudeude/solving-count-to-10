"""Independent H292 skeptical checks for original STANDARD ONE-card game."""
import unittest
from collections import Counter
from itertools import combinations
from math import comb
from random import Random

from game import deal,play
from final_round_reservation import independent_replay
from h292_dual_opening import (
    DEN,SIZES,worlds,choices,default_table,optimize,score,
    exact_best_response_audit,H292DualOpening
)

class H292Skeptical(unittest.TestCase):
    def test_exact_original_deck_mass_and_labeled_slot_consistency(self):
        self.assertEqual(DEN,11875500)
        for n,caps in SIZES.items():
            self.assertEqual(sum(w for _,w in worlds(n)),DEN)
            for counts,w in worlds(n):
                # Independently sequentially assign the three rank-1 cards,
                # then the three rank-2 cards from the reduced physical slots.
                a=[x for x,_ in counts]
                b=[y for _,y in counts]
                num=1
                total=30
                for s,ones in zip(caps,a):
                    num*=comb(s,ones)
                for s,ones,twos in zip(caps,a,b):
                    num*=comb(s-ones,twos)
                self.assertEqual(num,w)
                self.assertEqual(sum(a),3)
                self.assertEqual(sum(b),3)
            self.assertEqual(SIZES[n],tuple(30//n+(i<30%n)
                                              for i in range(n)))

    def test_frozen_exact_objectives_and_best_responses(self):
        expected={4:6458564,5:5397020,6:4960100}
        baselines={4:6285300,5:5353640,6:4449000}
        for n in (4,5,6):
            tables,info=optimize(n)
            self.assertEqual(info['both_count'],expected[n])
            self.assertEqual(info['baseline'][0],baselines[n])
            self.assertEqual(score(n,tables)[0],expected[n])
            self.assertGreater(expected[n],baselines[n])
            self.assertGreater(exact_best_response_audit(n),0)

    def test_private_rules_obey_available_actions(self):
        for n in (4,5,6):
            policy=H292DualOpening(n)
            for seat,cap in enumerate(SIZES[n]):
                for a in range(4):
                    for b in range(4):
                        if a+b>cap:continue
                        hand=tuple([1]*a+[2]*b+
                                   [3]*(cap-a-b))
                        out=policy(hand,1,(),seat,Random(1))
                        self.assertIn(out,hand)
                        code=policy.tables[seat][(a,b)]
                        self.assertEqual(out if out<=2 else 0,code)

    def test_original_engine_public_and_monte_carlo_calibration(self):
        for n in (4,5,6):
            policy=H292DualOpening(n)
            games=900
            both=0
            for j in range(games):
                seed=2039920100+1000*n+j
                hands=deal(n,Random(seed))
                self.assertEqual(tuple(map(len,hands)),SIZES[n])
                won,history=play(hands,policy,Random(seed+10000000),
                                 cards_per_turn=1,trace=True)
                both+=int(history[0][2]>2)
                if j<15:
                    self.assertEqual(independent_replay(hands,history)>10,won)
                    for ix,(_before,moves,_after) in enumerate(history):
                        self.assertEqual(
                            tuple(s for s,_ in moves),
                            tuple(s for s,h in enumerate(hands)
                                  if len(h)>ix))
            expected=score(n,optimize(n)[0])[0]/DEN
            # Four standard deviations is substantially narrower than
            # plausible gross prior or illegal-action modeling errors.
            sd=(expected*(1-expected)/games)**.5
            self.assertLess(abs(both/games-expected),4*sd)

    def test_no_stolen_h196_h216_h262_posterior(self):
        # First-turn changes mean the champion's conditioned posterior may
        # not be reused. H292 must have an explicitly different continuation.
        for n in (4,5,6):
            contender=H292DualOpening(n)
            self.assertEqual(contender.fallback.mode,
                             'count_first_certificate')
            self.assertNotEqual(type(contender.fallback).__name__,
                                'H196BidirectionalSix')
            self.assertNotEqual(type(contender.fallback).__name__,
                                'H216FivePortfolio')
            self.assertNotEqual(type(contender.fallback).__name__,
                                'H262CoherentFour')

if __name__=='__main__':
    unittest.main()
