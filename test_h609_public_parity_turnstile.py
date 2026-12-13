"""Independent H609 scheduled-access numerical and physical skepticism."""
import unittest
from random import Random
from collections import Counter
from unittest.mock import patch
from game import deal, play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h609_public_parity_turnstile import (
    CAP, STARTS, H609ParityTempo, H609FourOpening, tempo_choice, cohort,
    h609_four_plan,
)


def mock_public(players, target, used=1):
    """Type-correct *unit-test* history, not claimed to be a real deal."""
    h = []
    for i in range(CAP[players] - 2):
        rank = target if i < used else 10
        h.append((1, tuple((seat, rank if seat == 0 else 9)
                            for seat in range(players)), 1))
    return tuple(h)


class H609SkepticalTests(unittest.TestCase):
    def test_scheduled_collision_suppression_and_force(self):
        h = mock_public(5, 6, used=1)
        self.assertEqual(tempo_choice(5, "suppress", (3, 6), 6, h, 1, 6), 3)
        self.assertEqual(tempo_choice(5, "turnstile", (3, 6), 6, h, 1, 6), 3)
        self.assertEqual(tempo_choice(5, "suppress", (6, 8), 6, h, 0, 8), 8)
        self.assertEqual(tempo_choice(5, "turnstile", (6, 8), 6, h, 0, 8), 6)
        self.assertEqual(tempo_choice(5, "suppress", (6, 8), 6, h, 0, 6), 6)

    def test_gate_no_suppression_at_unique_or_unspent_target(self):
        for used in (0,2,3):
            h = mock_public(5, 6, used)
            self.assertEqual(tempo_choice(5, "turnstile", (3, 6), 6, h, 1, 6), 6)
        h = mock_public(5, 6, 1)
        self.assertEqual(tempo_choice(5, "turnstile", (3, 6, 6), 6, h, 1, 6), 6)
        self.assertEqual(tempo_choice(5, "turnstile", (3, 8), 6, h, 0, 8), 8)
        self.assertEqual(tempo_choice(5, "turnstile", (3, 6), 6, h[:-1], 1, 6), 6)
        with self.assertRaises(ValueError):
            tempo_choice(5, "other", (3, 6), 6, h, 1, 6)

    def test_four_short_seats_only(self):
        h = mock_public(4, 6, 1)
        with patch("h609_public_parity_turnstile.saturated_forced", return_value=None):
            self.assertEqual(tempo_choice(4,"turnstile",(6,8),6,h,0,8),8)
            self.assertEqual(tempo_choice(4,"turnstile",(6,8),6,h,3,8),6)
            self.assertEqual(tempo_choice(4,"turnstile",(6,8),6,h,2,6),8)

    def test_original_deck_one_per_seat_caps_and_posterior(self):
        for players in (4,5,6):
            seed = STARTS[players][0]
            original = deal(players, Random(seed))
            self.assertEqual(Counter(x for h in original for x in h),
                             Counter({r:3 for r in range(1,11)}))
            self.assertEqual(tuple(map(len,original)),
                             (8,8,7,7) if players == 4 else
                             (30//players,)*players)
            for mode in ("suppress","turnstile"):
                won, trace = play(original,H609ParityTempo(players, mode),
                                  Random(seed+10_000_000),trace=True)
                self.assertEqual(independent_replay(original,trace)>10,won)
                self.assertLessEqual(len(trace),CAP[players])
                self.assertTrue(won or len(trace)==CAP[players])
                self.assertTrue(all(tuple(s for s,v in row)
                                    == tuple(range(players))
                                    for _,row,_ in trace))
                if players==4 and len(trace)==7 and not won:
                    self.assertEqual(sum(len(x) for x in original)-4*len(trace),2)
                if players==4 and len(trace)>=6:
                    tables,_ = h609_four_plan(trace[:6],mode)
                    self.assertTrue(tables[0] and tables[1])

    def test_one_new_deal_per_count_matches_unchanged_first_prefix(self):
        for players in (4,5,6):
            original = deal(players,Random(STARTS[players][1]))
            base = play(original,champion_standard(players),
                        Random(STARTS[players][1]+10_000_000),trace=True)[1]
            for mode in ("suppress","turnstile"):
                changed = play(original,H609ParityTempo(players,mode),
                               Random(STARTS[players][1]+10_000_000),trace=True)[1]
                self.assertEqual(base[:CAP[players]-2],
                                 changed[:CAP[players]-2])


if __name__ == "__main__":
    unittest.main()
