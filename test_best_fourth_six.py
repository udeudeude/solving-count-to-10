"""Independent audits of exact public fourth-seat role optimization."""
import unittest
from collections import Counter
from random import Random

from best_fourth_six import BestValueFourthSix, public_best_fourth
from evolved_codebook import BookSix
from fourth_meta_six import FourthMetaSix, fourth_meta_scores, fourth_public_seat
from public_meta_team_six import BestPublicNominationSix, best_public_nomination
from final_round_reservation import independent_replay
from game import deal, play


def states():
    for seed in range(97998000, 97998100):
        hands=deal(6, Random(seed))
        _,hist=play(hands,BookSix(),trace=True,cards_per_turn=1)
        if len(hist)<4:
            continue
        h=hist[:3]
        used=Counter(v for _,moves,_ in h for _,v in moves)
        if any(used[v]==3 for v in range(h[-1][2],11)):
            continue
        yield hands,h


class PublicValueFourthTests(unittest.TestCase):
    def test_public_selection_includes_incumbent_expected_value(self):
        n=0
        for hands, history in states():
            seat, plan, (value, old, mass, gains) = public_best_fourth(history)
            _, team, _, diag=best_public_nomination(history)
            self.assertNotIn(seat, team)
            self.assertGreaterEqual(value, old)
            self.assertEqual(mass, diag[1])
            self.assertEqual(len(gains),3)
            self.assertTrue(plan)
            self.assertEqual(public_best_fourth(tuple(history))[0],seat)
            n+=1
            if n>=4:break
        self.assertEqual(n,4)

    def test_independent_private_hand_score_parity(self):
        n=0
        for hands, h in states():
            seat,plan,_=public_best_fourth(h)
            hand=list(hands[seat])
            for _,moves,_ in h:
                hand.remove(dict(moves)[seat])
            pair=tuple(sorted(hand))
            if pair[0]==pair[1]:
                continue
            a,b,phys=fourth_meta_scores(pair,h[-1][2],h,seat,
                                       nominated_seat=seat)
            self.assertGreater(phys,0)
            old=BestPublicNominationSix()(pair,h[-1][2],h,seat,Random(0))
            score={pair[0]:a,pair[1]:b}
            self.assertGreaterEqual(score[plan[pair]],score[old])
            expected=old if score[old]==max(a,b) else (
                pair[0] if a>b else pair[1])
            self.assertEqual(plan[pair],expected)
            n+=1
            if n>=2:break
        self.assertEqual(n,2)

    def test_one_card_independent_replay_and_opening_parity(self):
        for seed in range(97998500,97998505):
            hands=deal(6,Random(seed))
            old,trace_old=play(hands,FourthMetaSix(),trace=True,cards_per_turn=1)
            new,trace=play(hands,BestValueFourthSix(),trace=True,cards_per_turn=1)
            self.assertEqual(trace[:3],trace_old[:3])
            self.assertEqual((independent_replay(hands,trace)>10),new)
            self.assertTrue(all(len(plays)==6 for _,plays,_ in trace))

    def test_invalid_state(self):
        with self.assertRaises(ValueError):public_best_fourth(())
        with self.assertRaises(ValueError):BestValueFourthSix(object())


if __name__=="__main__":
    unittest.main()
