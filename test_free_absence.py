"""Exhaustively audit public negative claims against unrevealed real hands."""
from random import Random
import unittest
from game import deal, play
from multiplayer_results import coordinated,NUMBER_OF_PLAYERS
from free_absence import FreeAbsence,audit

class FreeAbsenceTests(unittest.TestCase):
    def test_obsolete_play_proves_missing_owned_future(self):
        p=FreeAbsence(6,3,"all")
        # An obsolete play later can prove a player lacks their future assignment.
        hist=((1,((0,1),(1,2),(2,3),(3,8),(4,9),(5,10)),4),)
        # On round 1, target 4, player 1 is assigned future value 7.
        hist += ((4,((0,1),(1,2),(2,6),(3,7),(4,8),(5,9)),4),)
        absent=p.public_absences(hist)
        self.assertIn(7,absent[1])

    def test_none_identically_reproduces_champion(self):
        for n in (4,5,6):
            NUMBER_OF_PLAYERS[0]=n
            h=1 if n==4 else 3
            old=coordinated(horizon=h,certificate_first=True)
            none=FreeAbsence(n,h,"none")
            for seed in range(100):
                hands=deal(n,Random(9000000+seed))
                self.assertEqual(play(hands,old),play(hands,none))

    def test_inferred_absence_sound_on_actual_games(self):
        for n in (4,5,6):
            for mode in ("none","target","all"):
                p=FreeAbsence(n,1 if n==4 else 3,mode)
                for seed in range(45):
                    hands=deal(n,Random(8000000+seed))
                    won,hist=play(hands,p,trace=True)
                    audit(hands,p,hist)
                    self.assertEqual(won,hist[-1][2]>10)

if __name__=="__main__":
    unittest.main()
