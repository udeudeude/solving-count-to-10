"""H584 skeptical proof checks, independent miniature exhaustive game-tree oracle."""
import itertools
import random
import unittest
from collections import Counter
from functools import lru_cache

from game import play
from h579_balanced_backbone import deal
from h583_rainbow_hall import WITNESS as H583_WITNESS
from h584_complete_open_hands import (
    exact_winning_schedule, verify, collision_free_timetable, target_times)


def full_tree_bruteforce(hands, ranks, rounds):
    """Entire simultaneous game tree, no representative/cut/Hall assumptions."""
    state=tuple(tuple(sorted(hand)) for hand in hands)

    @lru_cache(None)
    def win(state, target, left):
        if target>ranks:
            return True
        if not left:
            return False
        for picks in itertools.product(*(sorted(set(hand)) for hand in state)):
            new=[]
            for hand,selected in zip(state,picks):
                cards=list(hand)
                cards.remove(selected)
                new.append(tuple(cards))
            multiplicity=Counter(picks)
            nxt=target
            while nxt<=ranks and multiplicity[nxt]==1:
                nxt+=1
            if win(tuple(new),nxt,left-1):
                return True
        return False

    return win(state,1,rounds)


class H584Completeness(unittest.TestCase):
    def test_all_3_rank_three_player_physical_deals(self):
        # All 1,680 physical three-by-three deals, with deduplication of copies.
        deck=(1,1,1,2,2,2,3,3,3)
        index=set(range(9))
        seen=set()
        wins=losses=0
        for a in itertools.combinations(range(9),3):
            leftover=index-set(a)
            for b in itertools.combinations(sorted(leftover),3):
                c=sorted(leftover-set(b))
                hands=tuple(tuple(sorted(deck[i] for i in subset))
                            for subset in (a,b,c))
                if hands in seen:
                    continue
                seen.add(hands)
                exact=exact_winning_schedule(hands,rank_count=3,rounds=3)
                brute=full_tree_bruteforce(hands,3,3)
                self.assertEqual(exact is not None,brute,(hands,exact))
                if exact is not None:
                    verify(hands,exact,3)
                    wins+=1
                else:
                    losses+=1
        # There are exactly 55 distinct rank-occupancy deals after identical copies are quotient out.
        self.assertEqual(len(seen),55)
        self.assertEqual(wins+losses,len(seen))
        print("H584 miniature exhaustive:",len(seen),"deals,",wins,"wins,",losses,"impossible")

    def test_miniature_true_impossibility(self):
        hands=((1,2,3),(4,4,4))
        self.assertFalse(full_tree_bruteforce(hands,4,2))
        self.assertIsNone(exact_winning_schedule(hands,rank_count=4,rounds=2))

    def test_empty_counting_rounds_enumerated(self):
        vectors=list(target_times(3,3,allow_empty=True))
        self.assertTrue(any(ts==(1,1,2) for ts,_ in vectors))
        self.assertTrue(any(ts==(0,0,0) for ts,_ in vectors))
        self.assertTrue(any(ts==(2,2,2) for ts,_ in vectors))

    def test_very_concentrated_five(self):
        # Known H583 obstruction to a *stronger* colorful Hall relaxation;
        # true complete game is nevertheless winnable.
        found=exact_winning_schedule(H583_WITNESS)
        self.assertIsNotNone(found)
        verify(H583_WITNESS,found)
        seed=20579056682
        hands=deal(5,seed)
        found=exact_winning_schedule(hands)
        self.assertIsNotNone(found)
        verify(hands,found)

    def test_collision_free_rows_can_be_chronologically_useless(self):
        # Original FIVE deal: each seat monopolizes an adjacent rank pair.
        hands=tuple(tuple([2*s+1]*3 + [2*s+2]*3) for s in range(5))
        odd=(1,3,5,7,9)
        even=(2,4,6,8,10)
        bad=(odd,odd,odd,even,even,even)
        # No duplicate number in ANY round and all thirty cards used.
        self.assertTrue(all(max(Counter(row).values())==1 for row in bad))
        for seat in range(5):
            self.assertEqual(Counter(row[seat] for row in bad),Counter(hands[seat]))
        # Reordering these six rows can never count ten ranks: each row
        # contains only one parity, so counts at most ONE consecutive rank.
        for even_positions in itertools.combinations(range(6),3):
            rows=tuple(even if i in even_positions else odd for i in range(6))
            target=1
            for row in rows:
                counts=Counter(row)
                while target<=10 and counts[target]==1:
                    target+=1
            self.assertLessEqual(target,7)
        good=((1,3,5,7,9),(2,3,5,7,10),(1,4,5,8,9),
              (2,3,6,7,10),(1,4,6,8,9),(2,4,6,8,10))
        self.assertTrue(verify(hands,good))
        oracle=exact_winning_schedule(hands)
        self.assertIsNotNone(oracle)
        verify(hands,oracle)

    def test_original_four_five_one_card_game(self):
        for n in (4,5):
            for seed in range(20584000000,20584000100):
                hands=deal(n,seed)
                rows=exact_winning_schedule(hands)
                self.assertIsNotNone(rows,(n,seed,hands))
                verify(hands,rows)
                def offline_full_info(hand,target,history,seat,rng):
                    return rows[len(history)][seat]
                won=play(hands,offline_full_info,random.Random(seed),cards_per_turn=1)
                self.assertTrue(won,(n,seed))
                self.assertEqual(len(rows),11-n)

    def test_unconditional_collision_free_originals(self):
        for n in (4,5,6):
            for seed in range(20584100000,20584100050):
                hands=deal(n,seed)
                rows=collision_free_timetable(hands)
                self.assertEqual(len(rows),11-n)
                self.assertTrue(all(max(Counter(row).values())==1 for row in rows))
                for seat in range(n):
                    remaining=Counter(hands[seat])-Counter(row[seat] for row in rows)
                    self.assertEqual(sum(remaining.values()),len(hands[seat])-(11-n))
                if n==4:
                    self.assertEqual(sum(len(hands[s])-len(rows) for s in range(n)),2)


if __name__=="__main__":
    unittest.main()
