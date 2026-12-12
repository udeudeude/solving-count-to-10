"""H578 independent physical-game and row-matching skepticism."""
import unittest
from collections import Counter
from itertools import combinations
from random import Random

from game import deal,play
from h578_complete_exchange_constructor import (
    EDGES,complete_graph,construct,times_for,
)


def independent_matching_dp(pairs,full):
    """Independent search: enumerate entire row matchings, not individual edges."""
    times=times_for(pairs)
    allowed=[]
    for u,v,x,y in full:
        a=next(r for r in pairs[u] if r!=x)
        b=next(r for r in pairs[v] if r!=y)
        allowed.append(set(range(6))-{times[a],times[b]})
    reachable={0}
    for t in range(6):
        edges=[i for i in range(10) if t in allowed[i]]
        matchings=[0]+[1<<i for i in edges]
        matchings += [(1<<i)|(1<<j) for i,j in combinations(edges,2)
                      if not(set(EDGES[i])&set(EDGES[j]))]
        reachable={occupied|group for occupied in reachable for group in matchings
                   if not occupied&group}
    return ((1<<10)-1) in reachable


class H578Skeptic(unittest.TestCase):
    def test_canonical_4_5_6_standard_rules(self):
        for players,sizes,limit in (
            (4,(8,8,7,7),7),
            (5,(6,6,6,6,6),6),
            (6,(5,5,5,5,5,5),5),
        ):
            for seed in range(20):
                hands=deal(players,Random(578000+seed))
                self.assertEqual(tuple(map(len,hands)),sizes)
                self.assertEqual(Counter(r for h in hands for r in h),
                                 Counter({r:3 for r in range(1,11)}))
                won,history=play(hands,
                    lambda hand,target,history,seat,rng:max(hand),
                    Random(seed),trace=True,cards_per_turn=1)
                self.assertLessEqual(len(history),limit)
                self.assertTrue(all(len(row[1])==players for row in history))

    def test_independent_dp_and_actual_original_engine(self):
        rng=Random(5781232026)
        for trial in range(400):
            ranks=list(range(1,11));rng.shuffle(ranks)
            pairs=tuple(tuple(sorted(ranks[2*i:2*i+2])) for i in range(5))
            graph=tuple(sorted(rng.sample(EDGES,trial%11)))
            choices={}
            for seat in range(5):
                incidents=[e for e in graph if seat in e]
                stock=[pairs[seat][0]]*2+[pairs[seat][1]]*2
                rng.shuffle(stock)
                for edge,rank in zip(incidents,stock):
                    choices[seat,edge]=rank
            swaps=tuple((u,v,choices[u,(u,v)],choices[v,(u,v)])
                        for u,v in graph)
            full=complete_graph(pairs,swaps)
            self.assertTrue(independent_matching_dp(pairs,full))
            hands,rows,appointments=construct(pairs,swaps)
            self.assertGreaterEqual(len(set(appointments)),5)
            self.assertEqual(len(rows),6)
            self.assertTrue(all(len(set(row))==5 for row in rows))
            def hindsight_policy(hand,target,history,player,rng):
                choice=rows[len(history)][player]
                assert choice in hand
                return choice
            won,history=play(hands,hindsight_policy,Random(0),
                             trace=True,cards_per_turn=1)
            self.assertTrue(won)
            self.assertLessEqual(len(history),6)

    def test_all_11_graph_sizes_including_empty_and_complete(self):
        pairs=((1,10),(2,9),(3,8),(4,7),(5,6))
        for size in range(11):
            graph=EDGES[:size]
            selected={}
            for seat in range(5):
                edges=[e for e in graph if seat in e]
                supply=[pairs[seat][0]]*2+[pairs[seat][1]]*2
                for e,r in zip(edges,supply):
                    selected[seat,e]=r
            swaps=tuple((u,v,selected[u,(u,v)],selected[v,(u,v)])
                        for u,v in graph)
            self.assertTrue(independent_matching_dp(
                pairs,complete_graph(pairs,swaps)))
            construct(pairs,swaps)

    def test_reject_three_copies_sent(self):
        pairs=((1,2),(3,4),(5,6),(7,8),(9,10))
        with self.assertRaises(AssertionError):
            construct(pairs,((0,1,1,3),(0,2,1,5),(0,3,1,7)))

    def test_why_arbitrary_four_lists_are_insufficient(self):
        # K5's max matching has size 2, so four common colors hold only 8
        # exchanges. The H578 theorem relies on *structured* row lists.
        self.assertEqual(len(EDGES),10)
        for i,j in combinations(range(10),2):
            if not(set(EDGES[i])&set(EDGES[j])):
                self.assertEqual(len(set(EDGES[i]+EDGES[j])),4)
        self.assertLess(4*2,len(EDGES))


if __name__=="__main__":
    unittest.main()
