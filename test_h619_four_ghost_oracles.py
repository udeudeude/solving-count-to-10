"""H619 original FOUR ghost-row skeptical verification across three omniscient oracles.

All 30 physical cards are real, but the long-seat eighth bookkeeping
row is NOT an actual Count to 10 STANDARD round. This suite independently
checks the seven-round failure before using any solver or validator.
"""
import unittest
from collections import Counter
from random import Random

from game import deal, play
from global_oracle import replay_schedule, solve_oracle
from omniscient_oracle import independent_replay, omniscient_plan
from combinatorial_oracle import exact_matching_plan
from counting_relaxation import sorted_block_deal

GHOST_ROWS=(
    (1,2,3,4),
    (5,6,7,8),
    (9,1,2,3),
    (10,10,4,5),
    (1,2,3,4),
    (5,6,7,7),
    (8,8,9,9),
    (10,6),
)
GHOST_HANDS=[[row[p] for row in GHOST_ROWS if p<len(row)]
             for p in range(4)]


def independent_count(rows):
    target=1
    for row in rows:
        multiplicity=Counter(row)
        while target<=10 and multiplicity[target]==1:
            target+=1
    return target


class H619OriginalStandardGhostTests(unittest.TestCase):
    def test_constructed_physical_ghost_30_cards(self):
        self.assertEqual([len(h) for h in GHOST_HANDS],[8,8,7,7])
        self.assertEqual(Counter(x for h in GHOST_HANDS for x in h),
                         Counter({i:3 for i in range(1,11)}))
        self.assertEqual(independent_count(GHOST_ROWS[:7]),10)
        self.assertEqual(independent_count(GHOST_ROWS),11)

    def test_actual_four_game_refuses_ghost_extra_round(self):
        def scripted(hand,target,history,seat,rng):
            return GHOST_ROWS[len(history)][seat]
        won,public=play(GHOST_HANDS,scripted,Random(7),
                        trace=True,cards_per_turn=1)
        self.assertFalse(won)
        self.assertEqual(len(public),7)
        self.assertEqual(public[-1][2],10)
        self.assertEqual(len(public[-1][1]),4)

    def test_independent_oracles_reject_ghost_bookkeeping_win(self):
        attributed=tuple(tuple(enumerate(row)) for row in GHOST_ROWS)
        self.assertFalse(replay_schedule(GHOST_HANDS,attributed))
        self.assertEqual(independent_replay(GHOST_HANDS,GHOST_ROWS),10)

    def test_eighth_count_deadline_is_rejected_even_with_long_hand(self):
        with self.assertRaises(ValueError):
            solve_oracle(GHOST_HANDS,max_win_rounds=8,time_limit=.05)
        with self.assertRaises(ValueError):
            omniscient_plan(GHOST_HANDS,count_by_round=8,time_limit=.05)


    def test_two_rank_ghost_is_sharp_and_original_physical(self):
        # Two unplayed long-seat cards can counterfeit TWO counting ranks.
        rows=(
            (1,2,3,4),(5,6,7,8),(9,9,10,10),
            (1,1,2,2),(3,3,4,4),(5,5,6,6),(7,7,8,8),
            (9,10),  # ILLEGAL eighth two-seat extension
        )
        physical=[[row[p] for row in rows if p<len(row)] for p in range(4)]
        self.assertEqual(list(map(len,physical)),[8,8,7,7])
        self.assertEqual(Counter(v for h in physical for v in h),
                         Counter({v:3 for v in range(1,11)}))
        self.assertEqual(independent_count(rows[:7]),9)
        self.assertEqual(independent_count(rows),11)
        def scripted(hand,target,history,seat,rng):
            return rows[len(history)][seat]
        won,history=play(physical,scripted,Random(8),
                         trace=True,cards_per_turn=1)
        self.assertFalse(won)
        self.assertEqual(len(history),7)
        self.assertEqual(history[-1][2],9)
        self.assertFalse(replay_schedule(
            physical,tuple(tuple(enumerate(row)) for row in rows)))
        self.assertEqual(independent_replay(physical,rows),9)

    def test_five_six_limit_unchanged(self):
        for n,expected in ((5,6),(6,5)):
            hands=deal(n,Random(161900000+n))
            self.assertEqual([len(h) for h in hands],[expected]*n)
            # The final legal row is still a full n-player simultaneous row.
            self.assertEqual(max(map(len,hands)),expected)

    def test_combination_solver_retains_genuine_four_seven_row_witness(self):
        physical=sorted_block_deal(4)
        status,schedule,deadline,nodes=exact_matching_plan(physical)
        self.assertIs(status,True,(status,deadline,nodes))
        self.assertEqual(deadline,7)
        self.assertEqual(len(schedule),8)  # 30-card bookkeeping
        self.assertEqual(independent_count(schedule[:7]),11)
        self.assertEqual(independent_replay(physical,schedule),11)

if __name__=="__main__":
    unittest.main()
