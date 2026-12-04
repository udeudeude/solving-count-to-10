"""Independent skeptics for the double-target development study."""
import unittest
from random import Random
from collections import Counter
from game import deal,play
from double_target_standard import DoubleTarget,simple,variants
from final_round_reservation import independent_replay

class DoubleTargetSkeptical(unittest.TestCase):
    def test_no_override_without_private_multiplicity(self):
        for n in (4,5,6):
            base=simple(n)
            for seed in range(114002,114030):
                hands=deal(n,Random(seed))
                seen=[]
                def watch(hand,target,history,player,rng):
                    b=base(hand,target,history,player,rng)
                    for name,candidate in variants(n).items():
                        if name.startswith("double_") and hand.count(target)<2:
                            self.assertEqual(candidate(hand,target,history,player,Random(0)),b)
                    return b
                won,history=play(hands,watch,trace=True,cards_per_turn=1)
                self.assertEqual(independent_replay(hands,history)>10,won)

    def test_gate_and_stall_are_public(self):
        base=lambda h,t,history,p,rng: min(h)
        hand=(3,3,4,5)
        stopped=((3,((0,2),(1,7)),3),)
        advanced=((1,((0,1),(1,2)),3),)
        direct=DoubleTarget(base,0,"always")
        stalled=DoubleTarget(base,0,"stalled")
        self.assertEqual(direct(hand,3,(),0,Random(0)),3)
        self.assertEqual(stalled(hand,3,(),0,Random(0)),3) # base also 3
        self.assertEqual(stalled((2,3,3),3,(),0,Random(0)),2)
        self.assertEqual(stalled((2,3,3),3,advanced,0,Random(0)),2)
        self.assertEqual(stalled((2,3,3),3,stopped,0,Random(0)),3)

    def test_all_studies_one_card_and_physical_replay(self):
        for n in (4,5,6):
            policies=variants(n)
            for seed in range(130,142):
                hands=deal(n,Random(seed))
                self.assertEqual(Counter(v for hand in hands for v in hand),
                                 Counter({v:3 for v in range(1,11)}))
                for name,policy in policies.items():
                    win,history=play(hands,policy,trace=True,cards_per_turn=1)
                    self.assertEqual(independent_replay(hands,history)>10,win,(n,seed,name))
                    remaining=list(map(len,hands))
                    for _,moves,_ in history:
                        self.assertEqual(len(moves),sum(x>0 for x in remaining))
                        self.assertEqual(len({p for p,_ in moves}),len(moves))
                        for p,_v in moves:remaining[p]-=1
                    self.assertTrue(all(x>=0 for x in remaining))

    def test_frozen_preselection_has_no_hidden_hand_inputs(self):
        for n in (4,5,6):
            p=DoubleTarget(simple(n),3,"stalled")
            self.assertEqual(set(p.__call__.__code__.co_varnames[:6]),
                             {"self","hand","target","history","player","rng"})
            with self.assertRaises(ValueError):
                DoubleTarget(simple(n),0,"clairvoyant")

if __name__=="__main__":
    unittest.main()
