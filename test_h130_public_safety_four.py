"""H130: adversarially verify support and public nonregression."""
import unittest
from random import Random
from game import deal, play
from h128_four_true_prior import frozen_h110_four, CorrectedFourTeam, plan
from h130_public_safety_four import CertifiedFourTeam, certified_public_plan
from final_round_reservation import independent_replay


class H130PublicShieldTests(unittest.TestCase):
    def test_all_real_seats_use_only_public_veto_and_own_hand(self):
        for seed in range(833410000, 833410045):
            physical=deal(4,Random(seed))
            old,history=play(physical,frozen_h110_four(),
                             Random(seed+10000000),trace=True,cards_per_turn=1)
            new,trace=play(physical,CertifiedFourTeam(),
                           Random(seed+10000000),trace=True,cards_per_turn=1)
            self.assertEqual(history[:6],trace[:6])
            self.assertFalse(old and not new)
            self.assertEqual((independent_replay(physical,trace)>10),new)
            if len(history)>6:
                mapping,(worlds,oldwins,losses,gains)=certified_public_plan(history[:6])
                self.assertGreater(worlds,0)
                self.assertGreaterEqual(oldwins,losses)
                if mapping is None:
                    self.assertGreater(losses,0)
                    self.assertEqual(history,trace)
                else:
                    self.assertEqual(losses,0)
                    for seat in (0,1):
                        own=list(physical[seat])
                        for _before,moves,_after in history[:6]:
                            own.remove(dict(moves)[seat])
                        policy=CertifiedFourTeam()
                        a=policy(tuple(own),history[5][2],history[:6],seat,Random(1))
                        b=policy(tuple(reversed(own)),history[5][2],
                                 history[:6],seat,Random(999))
                        self.assertEqual(a,b)
                        self.assertIn(a,own)
    def test_public_certificate_is_consistent_with_h128_expected_mass(self):
        for seed in range(833420000,833420020):
            hands=deal(4,Random(seed))
            _win,history=play(hands,frozen_h110_four(),trace=True,cards_per_turn=1)
            if len(history)<=6:continue
            tables,stats=plan(history[:6],2,"initial")
            certified,(_worlds,_oldwins,losses,_gains)=certified_public_plan(history[:6])
            self.assertLessEqual(stats[0],stats[1])
            self.assertEqual(certified is not None,losses==0)
            if certified is not None:self.assertEqual(tables,certified)

    def test_independent_source_engine_all_compatible_worlds(self):
        """Independent brute original-game oracle; no use of H128 winner."""
        from collections import Counter
        from itertools import combinations_with_replacement
        from h128_four_true_prior import compatible, subtract
        checked=0
        for seed in range(833430000, 833430018):
            physical=deal(4, Random(seed))
            _won, full=play(physical, frozen_h110_four(),
                             Random(seed+10000000),trace=True,cards_per_turn=1)
            if len(full)<=6:continue
            prefix=full[:6]
            shown=Counter(v for _t,moves,_a in prefix for _p,v in moves)
            pool=tuple(3-shown[v] for v in range(1,11))
            pairs=tuple(h for h in combinations_with_replacement(range(1,11),2)
                        if subtract(pool,h) is not None)
            singles=tuple((v,) for v in range(1,11) if pool[v-1])
            reference=frozen_h110_four()
            allowed=tuple(tuple(h for h in (pairs if seat<2 else singles)
                                if compatible(prefix,seat,h,reference))
                          for seat in range(4))
            proposed,stats=plan(prefix,2,"initial")
            certified,(worlds,oldwins,losses,gains)=certified_public_plan(prefix)
            actual_worlds=actual_oldwins=actual_losses=actual_gains=0
            for h0 in allowed[0]:
                left0=subtract(pool,h0)
                for h1 in allowed[1]:
                    left1=subtract(left0,h1)
                    if left1 is None:continue
                    for h2 in allowed[2]:
                        left2=subtract(left1,h2)
                        if left2 is None:continue
                        for h3 in allowed[3]:
                            left3=subtract(left2,h3)
                            if left3 is None or any(left3):continue
                            residual=(h0,h1,h2,h3)
                            original=[list(dict(moves)[seat] for _t,moves,_a in prefix)
                                      + list(residual[seat]) for seat in range(4)]
                            old_actions={seat:reference(residual[seat],
                                prefix[-1][2],prefix,seat,Random(0))
                                for seat in (0,1)}
                            new_actions={seat:proposed[seat][residual[seat]]
                                for seat in (0,1)}
                            def source(actions):
                                def scripted(hand,target,history,seat,rng):
                                    turn=len(history)
                                    if turn<6:return dict(prefix[turn][1])[seat]
                                    if turn==6:
                                        return actions[seat] if seat<2 else residual[seat][0]
                                    return hand[0]
                                won,trace=play(original,scripted,Random(17),
                                               trace=True,cards_per_turn=1)
                                self.assertEqual(trace[:6],prefix)
                                self.assertEqual(list(map(len,original)),[8,8,7,7])
                                return won
                            old=source(old_actions)
                            new=source(new_actions)
                            actual_worlds+=1
                            actual_oldwins+=old
                            actual_losses+=int(old and not new)
                            actual_gains+=int(new and not old)
            self.assertEqual((actual_worlds,actual_oldwins,actual_losses,actual_gains),
                             (worlds,oldwins,losses,gains))
            self.assertEqual(certified is not None, actual_losses==0)
            checked+=1
            if checked==3:break
        self.assertEqual(checked,3)



if __name__=="__main__":
    unittest.main()
