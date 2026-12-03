"""Legality and skeptical regression checks for three-seat block plans."""
import unittest
from random import Random

from block_third_six import BlockThirdSix
from block_six import public_block_plan
from evolved_codebook import BookSix
from final_round_reservation import independent_replay
from game import deal,play
from third_six import ThirdSix,third_seat,third_scores


class BlockThirdSixTests(unittest.TestCase):
    def test_first_three_rounds_identity_and_witness(self):
        for seed in [89500000,89500079,89500088,89500111]:
            hands=deal(6,Random(seed))
            traces={}
            for name, policy in (("old",ThirdSix()),("new",BlockThirdSix())):
                victory,history=play(hands,policy,trace=True,cards_per_turn=1)
                self.assertEqual(victory,independent_replay(hands,history)>10)
                traces[name]=(victory,history)
                for r,(_before,moves,_after) in enumerate(history):
                    self.assertEqual(len(moves),6)
                    self.assertEqual(len({p for p,_ in moves}),6)
            self.assertEqual(traces["new"][1][:3],traces["old"][1][:3])
            if seed==89500079:
                self.assertTrue(traces["new"][0])
                self.assertFalse(traces["old"][0])

    def test_third_seat_exact_private_best_response(self):
        for seed in [89500000,89500079,89500102]:
            hands=deal(6,Random(seed))
            _,trace=play(hands,BookSix(),trace=True,cards_per_turn=1)
            if len(trace)<4 or trace[2][2]>10:
                continue
            history=trace[:3]
            seat=third_seat(history[-1][2])
            remainder=list(hands[seat])
            for _before, moves, _after in history:
                for p,v in moves:
                    if p==seat:
                        remainder.remove(v)
            if len(remainder)!=2 or len(set(remainder))!=2:
                continue
            expected=BlockThirdSix()(tuple(remainder),history[-1][2],history,seat,Random(0))
            s0,s1,_=third_scores(tuple(remainder),history[-1][2],history,seat,
                                  plan_builder=public_block_plan)
            best=max(s0,s1)
            self.assertEqual((s0 if expected==remainder[0] else s1),best)


if __name__=="__main__":
    unittest.main()
