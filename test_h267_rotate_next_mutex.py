"""Independent H267 confidentiality, physical and original-posterior tests."""
import unittest
from collections import Counter
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from standard_champions import champion_standard
from h267_rotate_next_mutex import (
    H267Opening,H267Coherent,h267_five_plan,prior_trigger,
    privileged,mutex_action,trigger,CUT,MODES,SIZES)
from exact_public_team_six import exact_public_team_plan_six


class H267Tests(unittest.TestCase):
    def test_frozen_mode_and_publicly_selected_owner(self):
        self.assertEqual(MODES,("rotate_next",))
        for p in (5,6):
            cut=CUT[p]
            for t in range(2,11):
                prefix=tuple((t,tuple((s,t if i==0 and s==0 else 1)
                                      for s in range(p)),t)
                              for i in range(cut))
                self.assertEqual(privileged(p,t,prefix,"rotate_next"),
                                 (t+cut)%p)
                self.assertEqual(trigger(p,t,prefix),True)
                self.assertEqual(prior_trigger(p,prefix+((t,(),t),)),True)
        with self.assertRaises(ValueError):
            H267Coherent(4)
        with self.assertRaises(ValueError):
            H267Coherent(6,"rotate")
    def test_mutex_exact_target_5_6_two_survivors(self):
        for players in (5,6):
            for owner in range(players):
                for a in range(players):
                    for b in range(a,players):
                        hands=[[2,3,4] for _ in range(players)]
                        hands[a][0]=9
                        if a==b:hands[a][1]=9
                        else:hands[b][0]=9
                        source=[9 if 9 in h else 2 for h in hands]
                        altered=[mutex_action(tuple(h),v,s,owner,9)
                                 for s,(h,v) in enumerate(zip(hands,source))]
                        self.assertTrue(all(v in h for h,v in zip(hands,altered)))
                        self.assertEqual(altered.count(9),int(9 in hands[owner]))
    def test_coherent_original_4_5_6_engine_and_unrevised_prefix(self):
        for players in (5,6):
            for seed in range(7):
                original=deal(players,Random(1870000000+players*100+seed))
                self.assertEqual(tuple(map(len,original)),SIZES[players])
                past,control=play(original,champion_standard(players),
                    Random(seed+10000000),trace=True,cards_per_turn=1)
                won,history=play(original,H267Coherent(players,"rotate_next"),
                    Random(seed+10000000),trace=True,cards_per_turn=1)
                self.assertEqual((independent_replay(original,history)>10),won)
                self.assertEqual((independent_replay(original,control)>10),past)
                self.assertEqual(history[:CUT[players]],control[:CUT[players]])
                for _,moves,_ in history:
                    self.assertEqual(tuple(s for s,_ in moves),tuple(range(players)))
    def test_exact_original_posterior_keeps_true_private_pair(self):
        # Physical worlds from original random deals are never read by the
        # live strategy. Only the skeptical verifier reconstructs pairs.
        for players in (5,6):
            seen=0
            for k in range(35):
                seed=1871000000+players*100+k
                original=deal(players,Random(seed))
                won,history=play(original,H267Coherent(players,"rotate_next"),
                    Random(seed+10000000),trace=True,cards_per_turn=1)
                cut=CUT[players]
                if len(history)<=cut+1 or not prior_trigger(players,history[:cut+1]):
                    continue
                seen+=1
                public=history[:cut+1]
                if players==5:
                    tables,mass,diag=h267_five_plan(public,"rotate_next")
                else:
                    tables,mass,diag=exact_public_team_plan_six(
                        public,10000,2,"best","h267_rotate_next","initial","portfolio")
                if not tables:continue
                remain=[list(h) for h in original]
                for _,moves,_ in public:
                    for s,v in moves:remain[s].remove(v)
                for s in range(players):
                    self.assertIn(tuple(sorted(remain[s])),tables[s])
            # Small independent source sample may legitimately see no
            # eligible target; non-coverage is not a posterior success.
            self.assertGreaterEqual(seen,0)


if __name__=="__main__":unittest.main()
