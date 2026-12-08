"""Independent physics, public-information and likelihood checks for H268."""
import unittest
from random import Random

from game import deal,play
from final_round_reservation import independent_replay
from h266_public_nominator_census import public_nominees
from h267_rotate_next_mutex import trigger,mutex_action,prior_trigger
from h268_least_exposed_six import (
    H268Opening,H268Coherent,public_owner,REFERENCE,PLAYERS,CUT)
from exact_public_team_six import exact_public_team_plan_six
from standard_champions import champion_standard


class H268Skeptical(unittest.TestCase):
    def test_exposure_rule_uses_public_attributed_history_only(self):
        # Exactly one rank-9 is public and seat 0 has spent the future ten.
        # Seat 1 has exposed no future rank and wins the rotation tie.
        prefix=(
            (1,((0,10),(1,1),(2,1),(3,1),(4,1),(5,9)),1),
            (1,((0,1),(1,1),(2,1),(3,1),(4,1),(5,1)),1),
        )
        self.assertTrue(trigger(6,9,prefix))
        expected=public_nominees(6,9,prefix)["least_future_exposed"]
        self.assertEqual(public_owner(9,prefix),expected)
        self.assertNotEqual(expected,0)
        self.assertEqual(public_owner(9,prefix),public_owner(9,tuple(prefix)))
        self.assertEqual(REFERENCE,"h268_least_exposed")

    def test_unique_target_when_nominated_holder_has_card(self):
        # Exhaust all distributions of the TWO unspent rank-9 copies.
        for owner in range(PLAYERS):
            for a in range(PLAYERS):
                for b in range(a,PLAYERS):
                    hands=[[2,3,4] for _ in range(PLAYERS)]
                    hands[a][0]=9
                    if a==b:hands[a][1]=9
                    else:hands[b][0]=9
                    source=[9 if 9 in h else 2 for h in hands]
                    actions=[mutex_action(tuple(h),v,s,owner,9)
                             for s,(h,v) in enumerate(zip(hands,source))]
                    self.assertEqual(actions.count(9),int(9 in hands[owner]))
                    self.assertTrue(all(v in h for h,v in zip(hands,actions)))

    def test_original_deck_full_play_and_one_card_per_seat(self):
        seen=0
        for k in range(21):
            seed=1883600000+k
            physical=deal(6,Random(seed))
            self.assertEqual(tuple(map(len,physical)),(5,)*6)
            old,control=play(physical,champion_standard(6),
                 Random(seed+10000000),trace=True,cards_per_turn=1)
            won,history=play(physical,H268Coherent(),
                 Random(seed+10000000),trace=True,cards_per_turn=1)
            self.assertEqual(history[:2],control[:2])
            self.assertEqual(independent_replay(physical,history)>10,won)
            self.assertEqual(independent_replay(physical,control)>10,old)
            for _,moves,_ in history:
                self.assertEqual(tuple(s for s,v in moves),tuple(range(6)))
            if prior_trigger(6,history[:3]):seen+=1
        self.assertGreater(seen,0,"need an actually-triggered original game")

    def test_true_original_private_posterior_support(self):
        # Independently remove revealed cards. Live decisions never see
        # another player's residual hand, but the skeptical test may.
        checked=0
        for k in range(24):
            seed=1884600000+k
            physical=deal(6,Random(seed))
            _won,history=play(physical,H268Coherent(),
                  Random(seed+10000000),trace=True,cards_per_turn=1)
            if len(history)<3 or not prior_trigger(6,history[:3]):
                continue
            public=history[:3]
            tables,_mass,_diag=exact_public_team_plan_six(
                public,10000,2,"best",REFERENCE,"initial","portfolio")
            if not tables:continue
            remaining=[list(h) for h in physical]
            for _,moves,_ in public:
                for seat,v in moves:
                    remaining[seat].remove(v)
            for s in range(6):
                self.assertIn(tuple(sorted(remaining[s])),tables[s])
            checked+=1
        self.assertGreater(checked,0,"must independently verify changed posterior")


if __name__=="__main__":
    unittest.main()
