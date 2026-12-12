"""H586 skeptical universal construction: original game, delayed target, stress cases."""
from collections import Counter
import itertools
import random
import unittest

from game import play
from h579_balanced_backbone import deal
from h583_rainbow_hall import WITNESS
from h586_universal_four_five import (
    universally_winning_schedule, residual_state, bad_seats,
)


def physical_replay(hands,rows):
    R=11-len(hands)
    assert len(rows)==R
    unused=[]
    for seat in range(len(hands)):
        original=Counter(hands[seat]); used=Counter(row[seat] for row in rows)
        assert not(used-original)
        unused.append(sum((original-used).values()))
    assert unused==([1,1,0,0] if len(hands)==4 else [0]*5)
    target=1
    for row in rows:
        assert len(row)==len(hands)
        multip=Counter(row)
        while target<=10 and multip[target]==1:
            target+=1
    assert target==11
    def offline_policy(hand,target,history,seat,rng):
        card=rows[len(history)][seat]
        assert card in hand
        return card
    assert play(hands,offline_policy,random.Random(1),cards_per_turn=1)


def rank_pair_matchings(remaining):
    if not remaining:
        yield ()
        return
    a=remaining[0]
    for b in remaining[1:]:
        rest=tuple(r for r in remaining if r not in (a,b))
        for suffix in rank_pair_matchings(rest):
            yield ((a,b),)+suffix


class H586Universal(unittest.TestCase):
    def test_stubborn_previous_hall_certificate_exclusions(self):
        # H579 seed: first balanced owners fail all 126 timing cuts.
        # Transfer-of-ownership theorem rescues without changing counting cuts.
        for n,seeds in ((4,(20580000214,)),
                        (5,(20579056682,20580000174))):
            for seed in seeds:
                hands=deal(n,seed)
                result=universally_winning_schedule(hands,True)
                physical_replay(hands,result['rows'])
                self.assertFalse(bad_seats(hands,result['final_owners'],result['times']))
        result=universally_winning_schedule(WITNESS,True)
        physical_replay(WITNESS,result['rows'])

    def test_all_945_five_monopoly_rank_pairings(self):
        count=0
        for matching in rank_pair_matchings(tuple(range(1,11))):
            assert len(matching)==5
            hands=tuple(tuple([a]*3+[b]*3) for a,b in matching)
            rows=universally_winning_schedule(hands)
            physical_replay(hands,rows)
            count+=1
        self.assertEqual(count,945)

    def test_new_original_random_four_and_five(self):
        for n in (4,5):
            for seed in range(20586100000,20586100400):
                hands=deal(n,seed)
                result=universally_winning_schedule(hands,True)
                physical_replay(hands,result['rows'])
                self.assertLessEqual(len(result['transfers']),n)
                self.assertFalse(bad_seats(hands,result['final_owners'],result['times']))
                self.assertLessEqual(max(Counter(result['times']).values()),3)

    def test_reject_invalid_hand_counts(self):
        h=[list(hand) for hand in deal(5,20586009999)]
        h[0][0]=11
        with self.assertRaises(AssertionError):
            universally_winning_schedule(h)


if __name__=="__main__":
    unittest.main()
