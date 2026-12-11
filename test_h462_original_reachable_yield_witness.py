"""Independent game-engine audit of exact H462 YIELD witnesses."""
import unittest
from collections import Counter
from random import Random

from game import play
from final_round_reservation import independent_replay
from h462_original_reachable_yield_witness import (
    PREFIX, OLD, YIELD, ROUNDS, original_hands, independent_count,
    independent_replay_case, theorem)


class H462WitnessTests(unittest.TestCase):
    def test_all_three_original_decks_and_length(self):
        for n in (4,5,6):
            hands=original_hands(n)
            self.assertEqual(len(hands),n)
            self.assertEqual(Counter(x for hand in hands for x in hand),
                             Counter({rank:3 for rank in range(1,11)}))
            self.assertEqual(tuple(map(len,hands)),
                             (8,8,7,7) if n==4 else (30//n,)*n)
            self.assertEqual(len(PREFIX[n])+1,{4:7,5:5,6:4}[n])

    def test_independent_witnesses_win_and_no_fictional_round(self):
        for n in (4,5,6):
            evidence=theorem(n)
            self.assertTrue(evidence["incumbent_loses"])
            self.assertTrue(evidence["yield_wins"])
            self.assertEqual(evidence["yield_final_target"],11)
            if n==4:
                self.assertEqual(evidence["remaining_cards_four"],(1,1,0,0))
            else:
                self.assertEqual(independent_replay_case(n,OLD[n])[
                                     "intervention_target"],8)

    def test_actual_engine_replays_preagreed_public_chart(self):
        for n in (4,5,6):
            hands=original_hands(n)
            for action,expect in ((OLD[n],False),(YIELD[n],True)):
                # The chart is fixed before dealing and only consults the public
                # round number and seat; it never consults opponents' hands.
                rows=PREFIX[n]+(action,)
                def preagreed(own,target,history,seat,rng):
                    k=len(history)
                    if k<len(rows):
                        chosen=rows[k][seat]
                        # A globally legal preagreed chart must also specify
                        # a fallback on OTHER, unscripted deals. It can never
                        # demand a card absent from the actor's own hand.
                        return chosen if chosen in own else min(own)
                    self.assertEqual(len(own),1)
                    return own[0]
                win,trace=play(hands,preagreed,Random(n),
                               cards_per_turn=1,trace=True)
                self.assertEqual(win,expect,(n,action,trace))
                self.assertEqual(len(trace),ROUNDS[n])
                self.assertEqual((independent_replay(hands,trace)>10),win)
                self.assertEqual(trace[-1][2],
                                 independent_replay_case(n,action)["final_target"])
                self.assertEqual(tuple(tuple(v for _s,v in moves)
                    for _t,moves,_a in trace[:len(rows)]),rows)

    def test_row_multiplicity_symmetry_and_terminal_bound(self):
        for t in (5,7,8,9,10):
            for k in (1,2,3):
                # At current t, playing obsolete instead of t changes
                # multiplicity by exactly one without touching later ranks.
                row=[t]*k+[1]*(4-k)
                moved=[t]*(k-1)+[1]*(5-k)
                self.assertEqual(Counter(row)[t]-Counter(moved)[t],1)
            # If a penultimate round fails to advance, a final n-card row
            # cannot count more than n required singleton ranks.
            for n in (5,6):
                if t<11-n:
                    self.assertLess(t+n,11)


if __name__=="__main__":
    unittest.main()
