"""Adversarial checks for opening-aware SIX computation after the public 10 beacon.

In particular test ACTUAL private hands as hypothetical beliefs, not the other
way round. Opponent hands are never supplied to a live decision call.
"""
import unittest
from collections import Counter
from random import Random

from beacon_aware_six import BEACON, BeaconAwareSix
from exact_belief import prior_play_compatible, ExactPublicPosterior
from final_round_reservation import independent_replay
from game import deal, play
from joint_six import public_team_plan
from public_meta_team_six import best_public_nomination
from best_fourth_six import public_best_fourth
from target_yield_six import control
from yield_opening_aware_six import YIELD_REBALANCED


def remaining_pair(hands, transcript, p):
    cards=list(hands[p])
    for _, moves, _ in transcript:
        cards.remove(dict(moves)[p])
    return tuple(sorted(cards))


class BeaconPosteriorTests(unittest.TestCase):
    def test_all_primary_modes_one_card_public_replay(self):
        for players in (4,5,6):
            policy=BEACON if players==6 else control(players)
            for seed in range(191600000,191600075):
                hands=deal(players,Random(seed))
                win,hist=play(hands,policy,trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(hands,hist)>10,win)
                if players==4:
                    self.assertEqual(sorted(map(len,hands)),[7,7,8,8])
                for r,(_,moves,_) in enumerate(hist):
                    active=tuple(i for i,h in enumerate(hands) if len(h)>r)
                    self.assertEqual(tuple(p for p,_ in moves),active)

    def test_public_signal_not_a_hidden_hand_leak(self):
        witnessed=0
        wrong_prior=0
        for seed in range(192600000,192602400):
            hands=deal(6,Random(seed))
            _,hist=play(hands,BEACON,trace=True,cards_per_turn=1)
            if (len(hist)<3 or hist[0][1][0]!=(0,10)
                    or hist[0][2]!=1):
                continue
            witnessed+=1
            opening=hist[:3]
            self.assertEqual(dict(opening[1][1])[0],1)
            self.assertEqual(sum(v==1 for _,v in opening[1][1]),1)
            for p in range(6):
                pair=remaining_pair(hands,opening,p)
                self.assertEqual(len(pair),2)
                self.assertTrue(prior_play_compatible(BEACON,pair,opening,p))
                if not prior_play_compatible(
                        YIELD_REBALANCED,pair,opening,p):
                    wrong_prior+=1
            if witnessed>=35 and wrong_prior:
                break
        self.assertGreaterEqual(witnessed,35)
        self.assertGreater(wrong_prior,0,"old posterior must reject a real beacon history")

    def test_exact_public_and_private_posterior_cohere(self):
        # Find a genuine beacon history while keeping the test deterministic.
        selected=None
        for seed in range(193600000,193602000):
            hands=deal(6,Random(seed))
            _,hist=play(hands,BEACON,trace=True,cards_per_turn=1)
            if (len(hist)>=3 and hist[0][1][0]==(0,10)
                    and hist[0][2]==1 and hist[2][2]<=10
                    and not any(Counter(v for _,moves,_ in hist[:3]
                                        for _,v in moves)[value] == 3
                                for value in range(hist[2][2],11))):
                selected=(hands,hist[:3])
                break
        self.assertIsNotNone(selected)
        hands,history=selected
        # Fully public role planning must use exactly the same physical
        # posterior for every publicly nominated team.
        seats, maps, d=public_team_plan(history,"fixed",BEACON)
        self.assertGreater(d[3],0)
        self.assertLessEqual(d[0],d[1])
        self.assertLessEqual(d[1],d[2])
        self.assertEqual(len(seats),2)
        self.assertEqual(set(seats),set(maps))
        me=seats[0]
        own=remaining_pair(hands,history,me)
        posterior=ExactPublicPosterior(BEACON,own,history,me)
        self.assertGreater(posterior.total,0)
        sample=posterior.draw(Random(42))
        self.assertEqual(set(sample),set(range(6))-{me})
        self.assertEqual(sum(map(len,sample.values())),10)
        for p,pair in sample.items():
            self.assertTrue(prior_play_compatible(BEACON,pair,history,p))

    def test_opening_identity_and_no_cross_deal_state(self):
        choices=[BeaconAwareSix(2),BeaconAwareSix(3),BeaconAwareSix(4)]
        for seed in range(194600000,194600018):
            hands=deal(6,Random(seed))
            _,baseline=play(hands,BEACON,trace=True,cards_per_turn=1)
            for policy in choices:
                win,hist=play(hands,policy,trace=True,cards_per_turn=1)
                self.assertEqual(hist[:3],baseline[:3])
                self.assertEqual(independent_replay(hands,hist)>10,win)

    def test_invalid_responder_counts(self):
        for n in (0,1,5,6):
            with self.assertRaises(ValueError):
                BeaconAwareSix(n)


if __name__=="__main__":
    unittest.main()
