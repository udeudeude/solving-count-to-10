"""Reachable FOUR STANDARD public-cut impossibility despite survival of 8,9,10."""
import unittest
from collections import Counter
from itertools import product
from game import play
from final_round_reservation import independent_replay
from terminal_cut_balance_standard import (
    advance, cut_possible, full_information_possible, state_from_prefix,
    first_public_death)

EARLY = (
    (1,2,9,10),
    (3,4,5,8),
    (6,7,1,2),
    (1,3,4,5),
    (2,3,6,7),
    (4,5,6,7),
)
RESIDUAL = ((8,9),(8,10),(9,),(10,))
SEVENTH = (8,10,9,10)

def fixed_deal():
    return tuple(
        tuple(row[p] for row in EARLY) + RESIDUAL[p]
        for p in range(4))

def scripted(hand,target,history,seat,rng):
    round_index=len(history)
    if round_index<6:
        choice=EARLY[round_index][seat]
    elif round_index==6:
        choice=SEVENTH[seat]
    else:
        choice=hand[0]
    return choice if choice in hand else min(hand)

class ReachableCutWitness(unittest.TestCase):
    def test_complete_source_game_and_four_independent_impossibilities(self):
        hands=fixed_deal()
        self.assertEqual(tuple(map(len,hands)),(8,8,7,7))
        self.assertEqual(Counter(v for h in hands for v in h),
                         Counter({v:3 for v in range(1,11)}))
        win,history=play(hands,scripted,trace=True,cards_per_turn=1)
        self.assertFalse(win)
        self.assertEqual(independent_replay(hands,history),history[-1][2])
        self.assertEqual(len(history),8)
        for r in range(6):
            self.assertEqual(tuple(v for _p,v in history[r][1]),EARLY[r])
        self.assertEqual(tuple(v for _p,v in history[6][1]),SEVENTH)
        residual,target=state_from_prefix(hands,history[:6])
        self.assertEqual(target,8)
        self.assertEqual(residual,RESIDUAL)
        self.assertIsNone(first_public_death(history[:6]))
        seen=Counter(v for h in residual for v in h)
        counts=tuple(seen[v] for v in range(1,11))
        self.assertEqual(counts,(0,0,0,0,0,0,0,2,2,2))
        self.assertFalse(cut_possible(target,counts,4,2))
        self.assertFalse(full_information_possible(residual,target))
        for a,b in product((0,1),repeat=2):
            first=(residual[0][a],residual[1][b],9,10)
            t=advance(target,first)
            last=(residual[0][1-a],residual[1][1-b])
            self.assertLessEqual(advance(t,last),10)
        self.assertEqual(tuple(p for p,_v in history[7][1]),(0,1))

if __name__=="__main__":
    unittest.main()
