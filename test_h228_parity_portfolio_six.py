"""H228 independent source skepticism: correct physical deal, no postdeal leaks."""
import unittest
from collections import Counter
from random import Random

from exact_public_team_six import exact_public_team_plan_six
from final_round_reservation import independent_replay
from game import deal, play
from h196_bidirectional_six import H196BidirectionalSix
from h228_parity_portfolio_six import H228ParityPortfolioSix, old_plan, expanded_plan
from standard_champions import champion_standard


class H228Skeptical(unittest.TestCase):
    def test_original_rules_all_priority_counts(self):
        for players, sizes in ((4,(8,8,7,7)), (5,(6,)*5), (6,(5,)*6)):
            seed = 1593600000+players
            hands = deal(players, Random(seed))
            self.assertEqual(tuple(map(len,hands)),sizes)
            self.assertEqual(Counter(c for hand in hands for c in hand),
                             Counter({v:3 for v in range(1,11)}))
            result, history = play(hands, champion_standard(players),
                                   Random(seed+10000000), trace=True,
                                   cards_per_turn=1)
            self.assertEqual(result, independent_replay(hands,history)>10)
            for turn, (_target, moves, _after) in enumerate(history):
                self.assertEqual(tuple(p for p,_v in moves),
                    tuple(p for p,size in enumerate(sizes) if size>turn))

    def test_expanded_exact_posterior_dominates_frozen_candidate(self):
        for seed in (1571600003, 1561600019, 1581600077):
            hands = deal(6,Random(seed))
            _won, history = play(hands,H196BidirectionalSix(),
                                Random(seed+10000000),trace=True,cards_per_turn=1)
            self.assertGreaterEqual(len(history),3)
            public = tuple(history[:3])
            old, mass, oldstats = old_plan(public)
            new, n_mass, newstats = expanded_plan(public)
            self.assertEqual(bool(old), bool(new))
            self.assertEqual(mass,n_mass)
            self.assertEqual(oldstats[0],newstats[0])
            if old:
                self.assertGreater(mass,0)
                self.assertGreaterEqual(newstats[2],oldstats[2])
                for seat in range(6):
                    self.assertEqual(set(old[seat]),set(new[seat]))
                    for pair, choice in new[seat].items():
                        self.assertIn(choice, pair)
            else:
                self.assertEqual(n_mass,0)

    def test_live_own_pair_only_and_h196_opening_frozen(self):
        seed = 1571600003
        hands = deal(6, Random(seed))
        actor = H228ParityPortfolioSix()
        old_win, old_history = play(hands,H196BidirectionalSix(),
                                    Random(seed+10000000),trace=True,
                                    cards_per_turn=1)
        new_win, new_history = play(hands,actor,Random(seed+10000000),
                                    trace=True,cards_per_turn=1)
        self.assertEqual(new_history[:3],old_history[:3])
        self.assertEqual(old_win,independent_replay(hands,old_history)>10)
        self.assertEqual(new_win,independent_replay(hands,new_history)>10)
        if len(old_history)<=3:
            return
        public=tuple(old_history[:3])
        tables, _mass, _stats = expanded_plan(public)
        leftover=[list(hand) for hand in hands]
        for _target,moves,_after in public:
            for seat,value in moves:
                leftover[seat].remove(value)
        for seat,hand in enumerate(leftover):
            pair=tuple(sorted(hand))
            self.assertIn(pair,tables[seat])
            self.assertEqual(actor(hand,public[-1][2],public,seat,Random(53)),
                             tables[seat][pair])
            # Counterfactual own pair, same public transcript, must give
            # its fixed public response even without real opponent hands.
            for other_pair,expected in tables[seat].items():
                self.assertEqual(actor(other_pair,public[-1][2],public,
                                       seat,Random(999)),expected)

    def test_extended_mode_does_not_mutate_h196_path(self):
        seed=1571600003
        hands=deal(6,Random(seed))
        _won,hist=play(hands,H196BidirectionalSix(),
                       Random(seed+10000000),trace=True,cards_per_turn=1)
        public=tuple(hist[:3])
        self.assertEqual(old_plan(public),exact_public_team_plan_six(
            public,10000,2,"best","h116","initial","portfolio"))
        self.assertEqual(expanded_plan(public),expanded_plan(tuple(public)))


if __name__=="__main__":
    unittest.main()
