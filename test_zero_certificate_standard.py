"""H110 skeptical physical impossibility, rescued witnesses, no regression."""
import unittest
from collections import Counter
from random import Random
from anonymous_terminal_standard import CUT, AnonymousTerminal, anonymous_scores
from zero_certificate_standard import physical_fixed_action_impossible
from game import deal,play
from standard_champions import champion_standard, pre_h110_four
from final_round_reservation import independent_replay

class ZeroCertificateTests(unittest.TestCase):
    def test_two_independent_four_development_rescues_and_certificate(self):
        for seed in (911400502, 912400724):
            hands=deal(4,Random(seed))
            incumbent=pre_h110_four()
            candidate=AnonymousTerminal(4,incumbent,"all",0,True)
            old,oh=play(hands,incumbent,Random(seed+10_000_000),
                        trace=True,cards_per_turn=1)
            new,nh=play(hands,candidate,Random(seed+10_000_000),
                        trace=True,cards_per_turn=1)
            self.assertFalse(old,seed)
            self.assertTrue(new,seed)
            self.assertEqual(oh[:CUT[4]],nh[:CUT[4]])
            self.assertEqual(independent_replay(hands,nh)>10,new)
            prefix=oh[:CUT[4]]
            residual=[list(h) for h in hands]
            for _t,moves,_a in prefix:
                for p,v in moves:residual[p].remove(v)
            old_actions=dict(oh[CUT[4]][1])
            new_actions=dict(nh[CUT[4]][1])
            changes=0
            for p,old_rank in old_actions.items():
                if new_actions[p]==old_rank:continue
                scores,denom=anonymous_scores(4,tuple(sorted(residual[p])),
                                               prefix[-1][2],prefix)
                self.assertEqual(dict(scores)[old_rank],0)
                self.assertGreater(dict(scores)[new_actions[p]],0)
                self.assertTrue(physical_fixed_action_impossible(
                    hands,prefix,p,old_rank),(seed,p))
                changes+=1
            self.assertGreater(changes,0)

    def test_three_variants_own_hand_and_no_regressions(self):
        for players in (4,5,6):
            champion=champion_standard(players)
            guard=AnonymousTerminal(players,champion,"all",0,True)
            for seed in range(919000000+1000*players,
                              919000000+1000*players+35):
                physical=deal(players,Random(seed))
                old,oldh=play(physical,champion,Random(seed+10_000_000),
                              trace=True,cards_per_turn=1)
                new,newh=play(physical,guard,Random(seed+10_000_000),
                              trace=True,cards_per_turn=1)
                self.assertFalse(old and not new,(players,seed))
                self.assertEqual(oldh[:CUT[players]],newh[:CUT[players]])
                self.assertEqual(independent_replay(physical,newh)>10,new)
                for round_idx,(_t,moves,_after) in enumerate(newh):
                    self.assertEqual(tuple(p for p,_v in moves),
                       tuple(p for p,h in enumerate(physical) if len(h)>round_idx))

if __name__=="__main__": unittest.main()
