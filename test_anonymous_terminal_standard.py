"""Independent H106 labeled-card arithmetic, original-source, privacy checks."""
import unittest
from collections import Counter
from itertools import combinations
from math import comb
from random import Random

from anonymous_terminal_standard import (CUT, LAST_SLOTS, AnonymousTerminal,
                                         advance, anonymous_scores,
                                         available_outcomes)
from game import deal, play, lowest, lowest_useful
from final_round_reservation import independent_replay
from standard_champions import champion_standard

def independently_labeled_scores(players, hand, target, history):
    """Enumerate physical *copy indices*, never weighted rank-count recursion."""
    seen = Counter(v for _, moves, _ in history for _, v in moves)
    residual = Counter({v: 3 - seen[v] for v in range(1, 11)})
    outside = residual.copy()
    outside.subtract(hand)
    labeled = tuple(v for v in range(1, 11) for _ in range(outside[v]))
    wins = {v: 0 for v in set(hand)}
    for selection in combinations(range(len(labeled)), players-1):
        selected = Counter(labeled[j] for j in selection)
        for action in wins:
            current = selected.copy()
            current[action] += 1
            first = [current[v] for v in range(1, 11)]
            after = advance(target, first)
            if after > 10:
                wins[action] += 1
            else:
                left = [residual[v] - current[v] for v in range(1, 11)]
                wins[action] += int(advance(after, left) > 10)
    return wins, comb(len(labeled), players-1)

class AnonymousTerminalTests(unittest.TestCase):
    def test_combinatorial_normalization(self):
        for pool, drawn in (((2,1,1)+(0,)*7,2),
                            ((1,)*10,5), ((3,3,2,2)+(0,)*6,3)):
            allocations = available_outcomes(pool,drawn)
            self.assertEqual(sum(w for _,w in allocations),
                             comb(sum(pool), drawn))
            self.assertEqual(len(set(k for k,_ in allocations)),
                             len(allocations))

    def test_reachable_4_5_6_physical_states_independent_enumerator(self):
        for players in (4,5,6):
            checked = 0
            for seed in range(910000000+players*10000,
                              910000000+players*10000+75):
                initial = deal(players,Random(seed))
                won,transcript = play(initial,lowest_useful,
                    Random(seed+10_000_000),trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(initial,transcript)>10,won)
                if len(transcript) <= CUT[players]:
                    continue
                prefix = tuple(transcript[:CUT[players]])
                remaining = [list(hand) for hand in initial]
                for _t,moves,_after in prefix:
                    for p,v in moves:
                        remaining[p].remove(v)
                self.assertEqual(sum(map(len,remaining)),
                                 players+LAST_SLOTS[players])
                for hand in remaining:
                    scores,norm = anonymous_scores(players,
                         tuple(sorted(hand)),prefix[-1][2],prefix)
                    reference,denom = independently_labeled_scores(players,
                         hand,prefix[-1][2],prefix)
                    self.assertEqual(norm,denom)
                    self.assertEqual(dict(scores),reference)
                    self.assertTrue(all(0<=score<=norm for _,score in scores))
                checked+=1
                if checked>=3:
                    break
            self.assertGreaterEqual(checked,1,players)

    def test_unchanged_prefix_legal_actual_champion(self):
        for players in (4,5,6):
            incumbent = champion_standard(players)
            variants = (AnonymousTerminal(players,incumbent),
                AnonymousTerminal(players,incumbent,"zero"),
                AnonymousTerminal(players,incumbent,"nominee"),
                AnonymousTerminal(players,incumbent,"all",10),
                AnonymousTerminal(players,incumbent,"all",0,True))
            for variant in variants:
                for seed in range(910100000+players*10000,
                                  910100000+players*10000+3):
                    physical=deal(players,Random(seed))
                    a,older=play(physical,incumbent,Random(seed+10_000_000),
                                 trace=True,cards_per_turn=1)
                    b,newer=play(physical,variant,Random(seed+10_000_000),
                                 trace=True,cards_per_turn=1)
                    self.assertEqual(older[:CUT[players]],
                                     newer[:CUT[players]])
                    self.assertEqual(independent_replay(physical,newer)>10,b)
                    for r,(_t,moves,_after) in enumerate(newer):
                        expected=tuple(p for p,h in enumerate(physical)
                                       if len(h)>r)
                        self.assertEqual(tuple(p for p,_ in moves),expected)

    def test_bad_parameters(self):
        with self.assertRaises(ValueError):
            available_outcomes((1,2),2)
        with self.assertRaises(ValueError):
            AnonymousTerminal(3,lowest)
        with self.assertRaises(ValueError):
            anonymous_scores(5,(1,2),1,())

if __name__=="__main__":
    unittest.main()
