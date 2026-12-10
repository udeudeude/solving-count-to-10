"""Independent H367 skeptical physical-original and complete seventh-row checks."""
from collections import Counter
from itertools import product
import unittest
from h367_four_legal_synergy import (audit, physical_hands, PUBLIC_ROWS,
    RESIDUAL, LOSING_FIRST, WINNING_FIRST, WINNING_LAST)

def independently_advance(t, values):
    count = [values.count(v) for v in range(11)]
    while t <= 10 and count[t] == 1:
        t += 1
    return t

class H367Skeptic(unittest.TestCase):
    def test_physical_original_all_copies_and_correct_rounds(self):
        h = physical_hands()
        self.assertEqual(tuple(map(len,h)), (8,8,7,7))
        self.assertEqual(Counter(v for p in h for v in p),
                         Counter({v:3 for v in range(1,11)}))
        target = 1
        for row in PUBLIC_ROWS:
            self.assertEqual(len(row),4)
            target = independently_advance(target, list(row))
        self.assertEqual(target,5)

    def test_independent_all_first_and_last_choices(self):
        winners = []
        explored = 0
        for a in product(*[tuple(set(p)) for p in RESIDUAL]):
            rest = [list(p) for p in RESIDUAL]
            for i, v in enumerate(a):
                rest[i].remove(v)
            t = independently_advance(5, list(a))
            for b in product(*[tuple(set(h)) for h in rest]):
                explored += 1
                if independently_advance(t, list(b)) == 11:
                    winners.append((a,b))
        self.assertEqual(explored,144)
        self.assertEqual(len(winners),3)
        self.assertIn((WINNING_FIRST, WINNING_LAST),winners)
        self.assertTrue(all(a != LOSING_FIRST for a,b in winners))
        self.assertEqual(min(sum(x != y for x,y in zip(a,LOSING_FIRST))
                             for a,b in winners),3)
        self.assertEqual(audit()["unplayed_cards"],2)

    def test_no_eighth_round_ever(self):
        from game import play
        won, hist = play(physical_hands(),
                         lambda own, t, pub, seat, rng: min(own),
                         trace=True, cards_per_turn=1)
        self.assertLessEqual(len(hist),7)
        if not won:
            self.assertEqual(len(hist),7)

if __name__ == "__main__":
    unittest.main()
