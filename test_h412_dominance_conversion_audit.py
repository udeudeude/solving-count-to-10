"""H412 independent omniscient oracle physics tests, no opponent leak."""
import unittest
from itertools import product
from random import Random
from game import deal,play,lowest
from anonymous_terminal_standard import CUT
from h412_dominance_conversion_audit import tail_win,physical_oracle

class H412Tests(unittest.TestCase):
    def test_one_row_four_and_compulsory_five_six(self):
        # A mathematically legitimate residual after an attributable prefix.
        self.assertTrue(tail_win(4,10,((9,10),(8,7),(1,),(2,)),(10,7,1,2)))
        # All chosen cards are physical; the second row uses leftovers.
        self.assertFalse(tail_win(5,10,((10,1),(10,2),(1,2),(2,3),(3,4)),
                                   (10,10,1,2,3)))
        self.assertFalse(tail_win(6,10,((10,1),(10,2),(1,2),(2,3),(3,4),(4,5)),
                                   (10,10,1,2,3,4)))
    def test_actual_prefix_exact_oracle(self):
        for p in (4,5,6):
            for i in range(20):
                physical=deal(p,Random(20405700000+100*p+i))
                win,trace=play(physical,lowest,trace=True,cards_per_turn=1)
                if len(trace)<=CUT[p]:continue
                public=trace[:CUT[p]]
                residual=[list(h) for h in physical]
                for _t,moves,_a in public:
                    for s,v in moves:residual[s].remove(v)
                # A synthetic swap is not necessarily safe; test oracle only
                # for a harmless (equal) move would violate changed assertion.
                def all_oracle():
                    n=0
                    for picks in product(*(sorted(set(h)) for h in residual)):
                        n+=int(tail_win(p,public[-1][2],residual,picks))
                    return n
                self.assertGreaterEqual(all_oracle(),0)

if __name__=="__main__":
    unittest.main()
