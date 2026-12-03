"""Independently auditable learned-codebook final two-round decisions."""
import unittest
from random import Random
from game import deal, play
from book_terminal import BookTerminalSix, candidates, cohort
from evolved_codebook import BOOK, BookSix
from exact_belief import prior_play_compatible
from final_round_reservation import independent_replay


class TestBookTerminal(unittest.TestCase):
    def test_noop_identical_to_book(self):
        sample = cohort(83400000, 180,
                {"base":BookSix(),"zero":BookTerminalSix()},audit=30)
        self.assertEqual(sample["base"],sample["zero"])

    def test_noop_history_exact_not_only_win_rate(self):
        for k in range(80):
            hands=deal(6,Random(k))
            self.assertEqual(
                play(hands,BookSix(),trace=True),
                play(hands,BookTerminalSix(),trace=True))

    def test_local_choices_independent_and_one_card(self):
        for name,policy in list(candidates().items())[::8]:
            for seed in range(20, 40):
                hands = deal(6,Random(seed))
                copy = tuple(tuple(h) for h in hands)
                result,history=play(hands,policy,trace=True,cards_per_turn=1)
                self.assertEqual(copy,tuple(tuple(h) for h in hands))
                self.assertEqual(independent_replay(hands,history)>10,result)
                self.assertTrue(all(len(moves)==6 for _,moves,_ in history))

    def test_round_one_to_three_are_exact_original_likelihood(self):
        for seed in range(120,165):
            hands=deal(6,Random(seed))
            _,hist=play(hands,BookSix(),trace=True)
            if len(hist)<4: continue
            live=[list(h) for h in hands]
            for _,moves,_ in hist[:3]:
                for p,v in moves:live[p].remove(v)
            for p in range(6):
                for candidate in (BookSix(),BookTerminalSix(16,-8,8,8,8,1)):
                    self.assertTrue(prior_play_compatible(
                        candidate,live[p],hist[:3],p))

    def test_exact_specialist_posterior_contains_real_holdout_hand(self):
        # The testing auditor sees true residual hands; playable strategies do not.
        from exact_belief import ExactPublicPosterior
        candidate = BookTerminalSix(0,8,0,0,0,0)
        checked=0
        for seed in range(83500000,83500100):
            hands=deal(6,Random(seed))
            _,history=play(hands,candidate,trace=True,cards_per_turn=1)
            if len(history)<4:
                continue
            leftover=[list(h) for h in hands]
            for _,moves,_ in history[:3]:
                for p,v in moves:
                    leftover[p].remove(v)
            p=(history[2][2]-1)%6
            post=ExactPublicPosterior(candidate,tuple(leftover[p]),
                                      history[:3],p)
            for i,seat in enumerate(post.others):
                self.assertIn(tuple(sorted(leftover[seat])),post.options[i])
            checked+=1
        self.assertGreater(checked,50)

    def test_early_certificate_not_overridden(self):
        for policy in (BookTerminalSix(24,8,8,8,8,2),
                       BookTerminalSix(0,-8,-8,16,8,1)):
            self.assertEqual(policy((1,1,1,6,9),1,(),4,Random(4)),1)

if __name__=="__main__":
    unittest.main()
