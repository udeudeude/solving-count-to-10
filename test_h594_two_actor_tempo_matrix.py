"""H594 exact 2x2 hidden-action coordination matrix in STANDARD FOUR/FIVE/SIX.

All four cells have IDENTICAL physical original 30-card deal and public prefix.
Only two seats' simultaneous penultimate actions vary. Live private-hand
agents are not used: these are explicitly offline counterfactual scripts.
"""
import unittest
from collections import Counter
from itertools import product

from game import play
from final_round_reservation import independent_replay
from test_h593_withholding_paradox import (
    WITNESSES, initial_hands, independent_count,
    physical_after, ScriptedOfflineRows,
)


class H594Matrix(unittest.TestCase):
    def test_exact_four_cell_win_condition_all_counts(self):
        observed = {}
        for players, case in WITNESSES.items():
            initial = initial_hands(case)
            original_prefix = case["prefix"]
            assert Counter(v for h in initial for v in h) == Counter(
                {v:3 for v in range(1,11)})
            cells = {}
            for own in (8,10):
                for counterpart in (3,9):
                    penultimate = list(case["slow"])
                    penultimate[0] = own
                    penultimate[3] = counterpart
                    penultimate = tuple(penultimate)
                    played = original_prefix + (penultimate,)
                    before, progress = independent_count(played)
                    self.assertEqual(progress[-1][0], 8)
                    # Every action is physically available to its actual seat.
                    remaining = physical_after(initial, played)
                    original_choices = tuple(product(
                        *(sorted(set(h)) for h in remaining)))
                    winners = []
                    for final in original_choices:
                        reach, _ = independent_count(played + (final,))
                        if reach > 10:
                            winners.append(final)
                    if before > 10:
                        self.assertEqual((own,counterpart),(10,9))
                        chosen = ()
                        should_win = True
                        actual_rows = played
                    elif winners:
                        chosen = winners[0]
                        should_win = True
                        actual_rows = played + (chosen,)
                    else:
                        chosen = original_choices[0]
                        should_win = False
                        actual_rows = played + (chosen,)
                    result, hist = play(initial, ScriptedOfflineRows(actual_rows),
                                        cards_per_turn=1, trace=True)
                    self.assertEqual(result,should_win)
                    self.assertEqual((independent_replay(initial,hist)>10),result)
                    self.assertLessEqual(len(hist), {4:7,5:6,6:5}[players])
                    self.assertTrue(all(tuple(s for s,v in moves) == tuple(range(players))
                                        for _t,moves,_a in hist))
                    expected = (own == 8 and counterpart == 3 or
                                own == 10 and counterpart == 9)
                    self.assertEqual(should_win,expected)
                    if own == 8 and counterpart == 3:
                        self.assertEqual(len(winners),2 if players==4 else 1)
                        self.assertEqual(progress[-1][1],8)
                        self.assertEqual(independent_count(actual_rows)[0],11)
                    if own == 8 and counterpart == 9:
                        self.assertEqual(len(winners),0)
                        self.assertEqual(progress[-1][1],8)
                        self.assertFalse(any(9 in h for h in remaining))
                    if own == 10 and counterpart == 3:
                        self.assertEqual(len(winners),0)
                        self.assertEqual(progress[-1][1],9)
                        self.assertFalse(any(10 in h for h in remaining))
                    if own == 10 and counterpart == 9:
                        self.assertEqual(before,11)
                        self.assertEqual(len(hist),len(original_prefix)+1)
                    cells[f"{own}_{counterpart}"] = dict(won=should_win,
                        after_penultimate=progress[-1][1],
                        winning_final_rows=len(winners),
                        possible_final_rows=len(original_choices))
            observed[players] = cells
            print("H594_MATRIX", players, cells)
        for players,cells in observed.items():
            self.assertEqual([cells[f"{a}_{b}"]["won"] for a,b in
                ((8,3),(8,9),(10,3),(10,9))],[True,False,False,True])


if __name__ == "__main__":
    unittest.main()
