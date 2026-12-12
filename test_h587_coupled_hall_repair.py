"""Independent physical checks and sharp Hall obstruction examples for H587."""
import unittest
from collections import Counter
from random import Random
from game import play, lowest_useful
from h579_balanced_backbone import deal, possible_representatives
from h580_rank_window_certificate import find_short_blocks
from h586_universal_four_five import bad_seats, universally_winning_schedule
from h587_coupled_hall_repair import (
    FOUR_HANDS, FOUR_OWNERS, FOUR_TIMES, FIVE_HANDS, FIVE_OWNERS, FIVE_TIMES,
    coupled_repair, canonical_coupled_schedule, check_backbone,
    GREEDY_TRAP_HANDS, GREEDY_TRAP_OWNERS, GREEDY_TRAP_TIMES, optimal_repair,
)


def physical_replay(hands,rows):
    n=len(hands)
    assert len(rows)==11-n
    for seat,hand in enumerate(hands):
        played=Counter(row[seat] for row in rows)
        assert not (played-Counter(hand))
        assert sum((Counter(hand)-played).values())==len(hand)-(11-n)
    target=1
    for row in rows:
        assert len(row)==n
        cnt=Counter(row)
        while target<=10 and cnt[target]==1:target+=1
    assert target==11, (target,rows)
    def policy(hand,target,history,seat,rng):
        move=rows[len(history)][seat]
        assert move in hand
        return move
    assert play(hands,policy,Random(1),cards_per_turn=1)


class TestH587(unittest.TestCase):
    def test_sharp_initial_bad_seats_and_real_game_wins(self):
        for hands,owners,times,expected,repairs in (
            (FOUR_HANDS,FOUR_OWNERS,FOUR_TIMES,2,2),
            (FIVE_HANDS,FIVE_OWNERS,FIVE_TIMES,4,2),
        ):
            check_backbone(hands,owners,times)
            self.assertEqual(len(bad_seats(hands,owners,times)),expected)
            result=coupled_repair(hands,owners,times,True)
            self.assertEqual(len(result['transfers']),repairs)
            self.assertFalse(bad_seats(hands,result['final_owners'],times))
            physical_replay(hands,result['rows'])
            # An independent previous H586 constructor also wins these deals.
            physical_replay(hands,universally_winning_schedule(hands))

    def test_maximum_matching_beats_steepest_greedy_on_original_deal(self):
        hands=GREEDY_TRAP_HANDS
        owners=GREEDY_TRAP_OWNERS
        times=GREEDY_TRAP_TIMES
        self.assertEqual(len(bad_seats(hands,owners,times)),4)
        greedy=coupled_repair(hands,owners,times,True)
        optimum=optimal_repair(hands,owners,times,True)
        self.assertEqual(len(greedy['transfers']),3)
        self.assertEqual(len(optimum['transfers']),2)
        self.assertEqual(len(optimum['matching']),2)
        self.assertEqual(optimum['minimum_transfers'],2)
        self.assertEqual(set(optimum['initial_edges']), {(0,1),(0,2),(1,3)})
        physical_replay(hands,greedy['rows'])
        physical_replay(hands,optimum['rows'])

    def test_optimal_matching_and_greedy_agree_on_witness_wins(self):
        for hands,owners,times,min_moves in (
            (FOUR_HANDS,FOUR_OWNERS,FOUR_TIMES,2),
            (FIVE_HANDS,FIVE_OWNERS,FIVE_TIMES,2),
        ):
            answer=optimal_repair(hands,owners,times,True)
            self.assertEqual(len(answer['transfers']),min_moves)
            physical_replay(hands,answer['rows'])

    def test_prospective_seeds_physical_replays(self):
        for n,seed in ((4,20587002000),(5,20587102000)):
            for offset in range(300):
                hands=deal(n,seed+offset)
                result=canonical_coupled_schedule(hands,True)
                physical_replay(hands,result['rows'])
                if offset<50:
                    owners=next(possible_representatives(hands))
                    times=find_short_blocks(owners,n)
                    optimum=optimal_repair(hands,owners,times,True)
                    physical_replay(hands,optimum['rows'])
                    self.assertLessEqual(len(optimum['transfers']),len(result['transfers']))
                self.assertLessEqual(len(result['transfers']),2 if n==4 else 4)

    def test_canonical_game_rules_all_three_counts(self):
        for n,seed in ((4,20587004000),(5,20587104000),(6,20587204000)):
            for offset in range(100):
                hands=deal(n,seed+offset)
                self.assertEqual(tuple(map(len,hands)),
                                 {4:(8,8,7,7),5:(6,)*5,6:(5,)*6}[n])
                win,hist=play(hands,lowest_useful,Random(9),trace=True)
                self.assertLessEqual(len(hist),11-n)
                self.assertTrue(all(len(moves)==n for _,moves,_ in hist))
                self.assertTrue(all(len({s for s,v in moves})==n for _,moves,_ in hist))

if __name__=='__main__':unittest.main()
