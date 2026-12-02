"""Independent skeptical checks of finite exhaustive claims."""
import unittest
from itertools import combinations,product
from collections import Counter
from reduced_exact import (hand_partitions, omniscient_win, legal_moves,
                           run_private, apply)
from reduced_private_exact import PAIRS,run_convention

def independently_play(hands,convention):
    """A separate one-shot implementation; no calls to either game engine."""
    leftovers=[list(h) for h in hands]
    need=1
    while any(leftovers) and need<=3:
        plays=[]
        for player,h in enumerate(leftovers):
            unique=set(h)
            if len(unique)==3:
                pair=PAIRS[convention[player]]
            else:
                pair=tuple(sorted(unique))
            plays.extend(pair)
            for v in pair:
                h.remove(v)
        freq=Counter(plays)
        while need<=3 and freq[need]==1:
            need+=1
    return need>3

def physical_deals():
    """Deal nine distinguishable copies into three labeled three-card hands."""
    cards=(1,1,1,2,2,2,3,3,3)
    slots=frozenset(range(9))
    for first in combinations(range(9),3):
        rem=slots.difference(first)
        for second in combinations(sorted(rem),3):
            third=rem.difference(second)
            yield tuple(tuple(sorted(cards[i] for i in chosen))
                        for chosen in (first,second,sorted(third)))

class ReducedExactTests(unittest.TestCase):
    def test_exact_weights_match_independent_physical_deal_count(self):
        matrix=Counter(dict(hand_partitions(3)))
        physical=Counter(physical_deals())
        self.assertEqual(matrix,physical)
        self.assertEqual(sum(matrix.values()),1680)
        self.assertEqual(len(matrix),55)

    def test_exact_best_decentralized_independent_replay(self):
        physical=list(physical_deals())
        outcomes=[]
        for choice in product(range(3),repeat=3):
            outcomes.append(sum(independently_play(h,choice) for h in physical))
        self.assertEqual(max(outcomes),1032)
        self.assertEqual(min(outcomes),816)
        self.assertEqual(outcomes.count(1032),6)
        for hands in physical[::13]:
            for choice in product(range(3),repeat=3):
                self.assertEqual(run_convention(hands,choice),independently_play(hands,choice))

    def test_oracle_3_all_solvable_and_4_exact_failure_weight(self):
        self.assertTrue(all(omniscient_win(h,1,3) for h,_ in hand_partitions(3)))
        rows=list(hand_partitions(4))
        self.assertEqual(len(rows),415)
        self.assertEqual(sum(weight for _,weight in rows),34650)
        bad=[(hands,w) for hands,w in rows if not omniscient_win(hands,1,4)]
        self.assertEqual(len(bad),24)
        self.assertEqual(sum(w for _,w in bad),144)

    def test_forced_first_round_catastrophe(self):
        hands=((3,4,4,4),(2,2,2,3),(1,1,1,3))
        self.assertEqual([legal_moves(h) for h in hands],
                         [((3,4),),((2,3),),((1,3),)])
        remaining,target=apply(hands,1,((3,4),(2,3),(1,3)),4)
        self.assertEqual(target,3)
        self.assertTrue(all(3 not in hand for hand in remaining))
        self.assertFalse(omniscient_win(hands,1,4))

    def test_decentralized_never_beats_omniscient(self):
        for k in (3,4):
            for hands,_ in hand_partitions(k):
                if run_private(hands,k,True):
                    self.assertTrue(omniscient_win(hands,1,k))

if __name__=='__main__': unittest.main()
