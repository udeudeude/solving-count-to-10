"""Skeptical independent test suite for exact H95 anonymous cut theorem."""
import unittest
from collections import Counter
from itertools import combinations
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from terminal_cut_balance_standard import (
    advance,cut_possible,full_information_possible,state_from_prefix,
    first_public_death,CAPACITIES,CUT_ROUNDS,cohort)


def bruteforce(target,c,first_capacity):
    values=tuple(v for v in range(1,11) for _ in range(c[v-1]))
    for ix in combinations(range(len(values)),first_capacity):
        selection=set(ix)
        first=[values[j] for j in ix]
        final=[v for j,v in enumerate(values) if j not in selection]
        nxt=advance(target,first)
        if nxt>10 or advance(nxt,final)>10:
            return True
    return False


class TerminalCutTests(unittest.TestCase):
    def test_four_exceptions_with_all_needed_values_remaining(self):
        for triple in ((2,2,2),(2,3,1),(3,1,2),(3,2,1)):
            c=(0,)*7+triple
            self.assertFalse(cut_possible(8,c,4,2))
            self.assertFalse(bruteforce(8,c,4))
            self.assertTrue(all(c[v-1]>0 for v in (8,9,10)))
        for triple in ((1,2,3),(1,3,2),(2,1,3)):
            c=(0,)*7+triple
            self.assertTrue(cut_possible(8,c,4,2))
            self.assertTrue(bruteforce(8,c,4))

    def test_equal_rounds_random_inventory_against_independent_combinations(self):
        random=Random(551100001)
        for players in (5,6):
            first,last=CAPACITIES[players]
            for _ in range(220):
                cards=[v for v in range(1,11) for _ in range(3)]
                random.shuffle(cards)
                draw=cards[:first+last]
                c=tuple(draw.count(v) for v in range(1,11))
                target=random.randint(1,10)
                self.assertEqual(cut_possible(target,c,first,last),
                                 bruteforce(target,c,first),
                                 (players,target,c))

    def test_unequal_four_random_inventory_against_independent_combinations(self):
        random=Random(551100002)
        for _ in range(400):
            cards=[v for v in range(1,11) for _ in range(3)]
            random.shuffle(cards)
            draw=cards[:6]
            c=tuple(draw.count(v) for v in range(1,11))
            target=random.randint(1,10)
            self.assertEqual(cut_possible(target,c,4,2),
                             bruteforce(target,c,4),(target,c))

    def test_original_one_card_champion_engine_and_physical_bound(self):
        for players in (4,5,6):
            count=0
            policy=champion_standard(players)
            for seed in range(551200000+players*1000,551200000+players*1000+12):
                initial=deal(players,Random(seed))
                win,h=play(initial,policy,Random(seed+10_000_000),
                           trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(initial,h)>10,win)
                if len(h)<=CUT_ROUNDS[players]:
                    self.assertTrue(win)
                    continue
                residual,target=state_from_prefix(initial,h[:CUT_ROUNDS[players]])
                self.assertEqual(sum(map(len,residual)),sum(CAPACITIES[players]))
                c=Counter(x for hand in residual for x in hand)
                pub=cut_possible(target,tuple(c[v] for v in range(1,11)),
                                 *CAPACITIES[players])
                phys=full_information_possible(residual,target)
                self.assertFalse(phys and not pub)
                self.assertFalse(win and not phys)
                if first_public_death(h[:CUT_ROUNDS[players]]) is not None:
                    self.assertFalse(pub)
                count+=1
            self.assertGreater(count,0)

    def test_cohort_partition_and_source_check(self):
        for players in (4,5,6):
            counts=cohort(players,552000000+players*1000,8,audit=8)
            self.assertEqual(counts["deals"],8)
            self.assertGreater(counts["anonymous_possible"]+counts["early_win"],0)


if __name__=="__main__":
    unittest.main()
