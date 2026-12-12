"""H579 independent mathematical and original-engine skepticism."""
from collections import Counter
from itertools import combinations
from random import Random
import unittest

from game import deal as canonical_deal, play
from h579_balanced_backbone import (
    construct, deal, legal_sizes, possible_representatives, cuts_for,
)


def all_pairings(items):
    if not items:
        yield []
        return
    a=items[0]
    for j in range(1,len(items)):
        b=items[j]
        for rest in all_pairings(items[1:j]+items[j+1:]):
            yield [(a,b)]+rest


def independent_replay(hands,rows):
    remaining=[Counter(h) for h in hands]
    current=1
    for row in rows:
        assert len(row)==len(hands)
        for s,r in enumerate(row):
            assert remaining[s][r]>=1,(s,r)
            remaining[s][r]-=1
        counts={r:sum(q==r for q in row) for r in range(1,11)}
        for r in range(current,11):
            if counts[r]!=1:break
            current=r+1
    assert current==11
    for s,rest in enumerate(remaining):
        assert sum(rest.values()) == len(hands[s])-len(rows)
        assert all(v>=0 for v in rest.values())


class Skeptic(unittest.TestCase):
    def assert_winner(self,hands):
        out=construct(hands)
        self.assertIsNotNone(out, 'uncovered deal '+str(hands))
        rows=out['rows']
        independent_replay(hands,rows)
        self.assertEqual(len(rows),11-len(hands))
        def full_information_replay(hand,target,history,seat,rng):
            selected=rows[len(history)][seat]
            assert selected in hand
            return selected
        won,history=play(hands,full_information_replay,
                         Random(0),trace=True,cards_per_turn=1)
        self.assertTrue(won)
        self.assertLessEqual(len(history),11-len(hands))
        return out

    def test_official_4_5_6_rules_and_clustered_deadlines(self):
        deck=[r for r in range(1,11) for _ in range(3)]
        for n in (4,5,6):
            sizes=legal_sizes(n);idx=0;hands=[]
            for size in sizes:
                hands.append(tuple(deck[idx:idx+size]));idx+=size
            self.assertEqual(idx,30)
            self.assert_winner(tuple(hands))
            for seed in range(137):
                hands=deal(n,5700000000+seed)
                self.assertEqual(tuple(map(len,hands)),sizes)
                self.assertEqual([list(x) for x in hands],
                                 canonical_deal(n,Random(5700000000+seed)))
                self.assert_winner(hands)

    def test_all_945_five_pure_monopoly_pairings(self):
        k=0
        for pairs in all_pairings(list(range(1,11))):
            hands=tuple((a,)*3+(b,)*3 for a,b in pairs)
            self.assert_winner(hands)
            k+=1
        self.assertEqual(k,945)

    def test_all_45_concentrated_rank_pairs_30_completions_each(self):
        rng=Random(579667)
        for a,b in combinations(range(1,11),2):
            fixed=(a,)*3+(b,)*3
            remain=[r for r in range(1,11) for _ in range(3)
                    if r not in (a,b)]
            for _ in range(30):
                rng.shuffle(remain)
                hands=(fixed,)+tuple(tuple(remain[i:i+6])
                                     for i in range(0,24,6))
                self.assert_winner(hands)

    def test_balanced_assignment_fractional_quota(self):
        for n in (4,5,6):
            self.assertEqual(len(cuts_for(n)),{4:84,5:126,6:126}[n])
            for seed in range(200):
                hands=deal(n,57912345+seed)
                reps=next(possible_representatives(hands))
                for s in range(n):
                    quota=sum(x==s for x in reps)
                    self.assertGreaterEqual(quota,len(hands[s])//3)
                    self.assertLessEqual(quota,(len(hands[s])+2)//3)
                for rank,s in enumerate(reps,1):
                    self.assertIn(rank,hands[s])

    def test_deterministic_alternate_assignment_rescue(self):
        # A real physical original deal for which EVERY one of the 126
        # chronological cuts fails under the FIRST balanced representative.
        from h579_balanced_backbone import admissible, times_for_cuts
        hands=deal(5,20579056682)
        first=next(possible_representatives(hands))
        self.assertFalse(any(admissible(hands,first,times_for_cuts(cuts))
                             for cuts in cuts_for(5)))
        out=self.assert_winner(hands)
        self.assertEqual(out['assignments_checked'],2)


if __name__=='__main__':
    unittest.main()
