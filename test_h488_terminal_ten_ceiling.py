"""Independent skeptical H488 physical rank-ten, privacy and STANDARD checks."""
import unittest
from itertools import product
from random import Random
from collections import Counter
from game import deal
from h488_terminal_ten_ceiling import (PHASE, BLOCKS, PublicProxy,
    public_proxy_cut, physical_terminal_oracle, trial, paired_p)

def mirror_oracle(hands, n):
    """Deliberately separate two-round physical copying and scoring."""
    def recurse(current, rounds):
        if rounds == 0:
            return False
        from itertools import product
        for row in product(*(sorted(set(hand)) for hand in current)):
            if Counter(row)[10] == 1:
                return True
            if rounds > 1:
                new=[hand.copy() for hand in current]
                for h,v in zip(new,row):
                    h.remove(v)
                if recurse(new, rounds-1):
                    return True
        return False
    return recurse([list(h) for h in hands], 1 if n==4 else 2)


class H488Tests(unittest.TestCase):
    def test_complete_two_card_ten_allocations(self):
        for n in (5,6):
            valid=0
            for c in product(range(3),repeat=n):
                if sum(c)>3: continue
                hands=[[10]*x+[1]*(2-x) for x in c]
                want=sum(c)>0
                self.assertEqual(physical_terminal_oracle(hands,n),want)
                self.assertEqual(mirror_oracle(hands,n),want)
                valid+=1
            self.assertGreater(valid,25)

    def test_four_seven_round_terminal_short_hand_geometry(self):
        cases=[
            ([ [1,2],[3,4],[10],[10] ],False),
            ([ [10,9],[10,9],[10],[8] ],True),
            ([ [1,2],[3,4],[10],[9] ],True),
            ([ [10,10],[3,9],[8],[7] ],True),
            ([ [10,9],[10,8],[1],[2] ],True),
            ([ [1,2],[3,4],[7],[9] ],False),
        ]
        for h,want in cases:
            self.assertEqual(physical_terminal_oracle(h,4),want)
            self.assertEqual(mirror_oracle(h,4),want)

    def test_public_cut_uses_no_hidden_cards(self):
        for n in (5,6):
            empty=tuple()
            default=public_proxy_cut(n,empty)
            self.assertEqual(default,frozenset((0,)+(tuple(range(1,n//2)))))
            for seat in range(n):
                history=((1,((seat,10),),1),)
                a=public_proxy_cut(n,history)
                self.assertEqual(a,public_proxy_cut(n,history))
                self.assertTrue(0 in a)
                self.assertTrue(a.issubset(set(range(n))))
        with self.assertRaises(ValueError):
            public_proxy_cut(4,tuple())

    def test_live_choices_are_own_hand_only(self):
        for n in (5,6):
            response=tuple((1,tuple((j,1) for j in range(n)),1)
                           for _ in range(PHASE[n]))
            policy=PublicProxy(n,"proxy")
            seat=0
            select=policy((2,10),10,response,seat,Random(7))
            self.assertIn(select,(2,10))
            self.assertEqual(select,10 if seat in public_proxy_cut(n,response) else 2)
            self.assertEqual(policy((10,),10,response+response[:1],0,Random(7)),10)

    def test_original_deal_smoke_and_bytes(self):
        for n in (4,5,6):
            h=deal(n,Random(n+999))
            self.assertEqual(list(map(len,h)),[8,8,7,7] if n==4 else [30//n]*n)
            result=trial(n,BLOCKS[n][0],2)
            self.assertEqual(result["games"],2)
            self.assertGreaterEqual(result["max_fixed_prefix_terminal10_oracle_wins"],
                                    result["wins"]["champion"])
            for arm,wins in result["wins"].items():
                self.assertEqual(sum(bytes.fromhex(result["flags_hex"][arm])),wins)

    def test_pair_probability(self):
        self.assertEqual(paired_p(0,0),1)
        self.assertEqual(paired_p(0,8),1/128)
        self.assertEqual(paired_p(2,1),1)


if __name__=="__main__":
    unittest.main()
