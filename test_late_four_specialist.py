"""Skeptical FOUR long-short allocation and physical source tests."""
import unittest
from collections import Counter
from itertools import combinations
from random import Random
from game import deal,play
from exact_belief import prior_play_compatible
from final_round_reservation import advance, independent_replay
from late_four_specialist import score_late_four,reference_four,LateFourSpecialist

def episode(seed):
    ref=reference_four()
    hands=deal(4,Random(seed))
    won,h=play(hands,ref,Random(seed+10_000_000),
               trace=True,cards_per_turn=1)
    if len(h)<7 or h[5][2]>10:return None
    remaining=[list(x) for x in hands]
    for _,moves,_ in h[:6]:
        for p,v in moves:remaining[p].remove(v)
    assert [len(x) for x in remaining]==[2,2,1,1]
    return hands,h[:6],remaining

def independent_ordered_worlds(ref,own,h,me):
    """Separate ordered assignment enumerator, no score_late_four recursion."""
    shown=Counter(v for _,moves,_ in h for _,v in moves)
    physical=Counter({v:3-shown[v] for v in range(1,11)})
    physical.subtract(own)
    pool=[v for v in range(1,11) for _ in range(physical[v])]
    target=h[-1][2]
    other=1-me
    out=[0,0,0]
    for short2_idx in range(4):
        for short3_idx in range(4):
            if short3_idx==short2_idx:continue
            short2,short3=pool[short2_idx],pool[short3_idx]
            op=tuple(sorted(pool[i] for i in range(4)
                            if i!=short2_idx and i!=short3_idx))
            if not all(prior_play_compatible(ref,hand,h,p)
                       for p,hand in [(other,op),(2,(short2,)),(3,(short3,))]):
                continue
            action=ref(op,target,h,other,Random(0))
            spare=list(op);spare.remove(action)
            for j,choice in enumerate(own):
                moves=[None]*4
                moves[me]=choice
                moves[other]=action
                moves[2]=short2
                moves[3]=short3
                next_=advance(target,moves)
                other_own=list(own);other_own.remove(choice)
                out[j]+=int(next_>10 or
                            advance(next_,(other_own[0],spare[0]))>10)
            out[2]+=1
    return tuple(out)

class FourLateTests(unittest.TestCase):
    def test_exact_unseen_card_count_and_independent_score(self):
        ref=reference_four()
        found=0
        for seed in range(448400000,448400080):
            state=episode(seed)
            if state is None:continue
            _,h,rem=state
            for me in (0,1):
                own=tuple(rem[me])
                got=score_late_four(ref,own,h,me)
                expected=independent_ordered_worlds(ref,own,h,me)
                self.assertEqual(got,expected,(seed,me))
                self.assertGreater(got[2],0)
                self.assertLessEqual(got[2],12)
            found+=1
            if found>=4:break
        self.assertGreater(found,0)

    def test_exact_best_response_and_physical_replay(self):
        ref=reference_four()
        seen=0
        for seed in range(448400000,448400050):
            state=episode(seed)
            if state is None:continue
            hands,h,rem=state
            for me in (0,1):
                hand=tuple(rem[me]);target=h[-1][2]
                old=ref(hand,target,h,me,Random(0))
                new=LateFourSpecialist(ref,me)(hand,target,h,me,Random(0))
                self.assertIn(new,hand)
                a,b,total=score_late_four(ref,hand,h,me)
                if hand[0]!=hand[1]:
                    self.assertGreaterEqual(dict(zip(hand,(a,b)))[new],
                                            dict(zip(hand,(a,b)))[old])
                won,trace=play(hands,LateFourSpecialist(ref,me),
                               Random(seed+10_000_000),trace=True,cards_per_turn=1)
                self.assertEqual(won,independent_replay(hands,trace)>10)
                self.assertEqual(trace[:6],h)
            seen+=1
            if seen>=3:break
        self.assertGreater(seen,0)

if __name__=="__main__":
    unittest.main()
