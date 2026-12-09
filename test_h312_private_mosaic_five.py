"""Independent skeptical checks for original FIVE H312 private/public mosaic."""
import unittest
from collections import Counter
from random import Random
from exact_belief import candidate_pairs, prior_play_compatible
from game import deal, play
from final_round_reservation import independent_replay
from h312_private_mosaic_five import (
    MODES, STARTS, CAP, GAMES, H312Opening, H312CoherentFive,
    h312_five_plan, choose_dual, paired_p,
)

class H312Skeptic(unittest.TestCase):
    def test_frozen_protocol(self):
        self.assertEqual(MODES,("concentrated","dispersed"))
        self.assertEqual(STARTS,(2601150500,2602150500))
        self.assertEqual((GAMES,CAP),(300,5000))
        self.assertEqual(paired_p(0,0),1.0)
        self.assertEqual(paired_p(3,0),0.25)
        self.assertLess(paired_p(11,0),0.01)
        with self.assertRaises(ValueError):
            H312Opening("unregistered")
        with self.assertRaises(ValueError):
            H312CoherentFive("unregistered")

    def test_own_hand_private_mosaic_complement(self):
        samples=((1,1,2,4,5,8),(1,2,3,4,7,8),
                 (2,2,3,4,5,9),(1,1,1,4,8,9))
        for hand in samples:
            self.assertNotEqual(choose_dual(hand,"concentrated"),
                                choose_dual(hand,"dispersed"))
            for mode in MODES:
                for seat in range(5):
                    chosen=H312Opening(mode)(
                        hand,1,(),seat,Random(0))
                    self.assertIn(chosen,hand)
        # A public transition cannot reveal or inspect another seat's hand.
        first=((1,((s,3+s) for s in range(5)),1),)
        first=((1,tuple((s,s+3) for s in range(5)),1),)
        for mode in MODES:
            for seat in range(5):
                own=(1,1,2,5,8)
                self.assertIn(H312Opening(mode)(own,1,first,seat,Random(0)),own)

    def test_original_one_card_complete_game_and_own_pair_support(self):
        for mode in MODES:
            eligible=0
            for j in range(14):
                seed=2600150500+j
                original=deal(5,Random(seed))
                self.assertEqual(tuple(map(len,original)),(6,)*5)
                self.assertEqual(Counter(v for h in original for v in h),
                                 Counter({v:3 for v in range(1,11)}))
                won,public=play(original,H312CoherentFive(mode),
                                Random(seed+10000000),trace=True,cards_per_turn=1)
                weak,unmodified=play(original,H312Opening(mode),
                                      Random(seed+10000000),trace=True,
                                      cards_per_turn=1)
                self.assertEqual(public[:4],unmodified[:4])
                self.assertEqual(independent_replay(original,public)>10,won)
                self.assertEqual(independent_replay(original,unmodified)>10,weak)
                for _,moves,_ in public:
                    self.assertEqual(tuple(s for s,_ in moves),tuple(range(5)))
                if len(public)<=4:
                    continue
                eligible+=1
                prefix=public[:4]
                tables,mass,info=h312_five_plan(prefix,mode)
                if not tables:
                    self.assertIn(info[3],("capped_fallback",
                                           "physically_unwinnable"))
                    continue
                self.assertTrue(0<=info[1]<=info[2]<=mass)
                left=[list(h) for h in original]
                for _,moves,_ in prefix:
                    for s,v in moves:
                        left[s].remove(v)
                for seat,hand in enumerate(left):
                    pair=tuple(sorted(hand))
                    self.assertEqual(len(pair),2)
                    self.assertTrue(prior_play_compatible(
                        H312Opening(mode),pair,prefix,seat))
                    self.assertIn(pair,tables[seat])
                    self.assertIn(tables[seat][pair],pair)
            self.assertGreater(eligible,0)

    def test_manual_hypothetical_original_hand_replay(self):
        # Independent reconstruction checks the conditional posterior support.
        for mode in MODES:
            for seed in (2600150519,2600150520):
                hands=deal(5,Random(seed))
                _,history=play(hands,H312Opening(mode),
                                Random(seed+10000000),trace=True,cards_per_turn=1)
                if len(history)<5:
                    continue
                public=history[:4]
                spent=Counter(v for _,moves,_ in public for _,v in moves)
                residual=[v for v in range(1,11) for _ in range(3-spent[v])]
                for seat in range(5):
                    observed=[dict(moves)[seat] for _,moves,_ in public]
                    for pair in candidate_pairs(residual):
                        trial=list(pair)+observed
                        compatible=True
                        for turn,(target,_moves,_after) in enumerate(public):
                            action=H312Opening(mode)(
                                tuple(trial),target,public[:turn],seat,Random(0))
                            if action!=observed[turn]:
                                compatible=False
                                break
                            trial.remove(action)
                        self.assertEqual(compatible,prior_play_compatible(
                            H312Opening(mode),pair,public,seat),
                            (mode,seed,seat,pair))
if __name__=="__main__":
    unittest.main()
