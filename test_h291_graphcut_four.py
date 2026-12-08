"""Independent graph-cut exactness, original private posterior and replay."""
import unittest
from collections import Counter
from itertools import product
from random import Random
from game import deal,play
from final_round_reservation import independent_replay
from h262_public_ten_mutex import H262CoherentFour,h262_plan,TERMINAL
from h291_graphcut_four import H291GraphCutFour,h291_plan,mincut,SEEDS,GAMES

class H291Independent(unittest.TestCase):
    def test_min_cut_vs_independent_brute_energy(self):
        rng=Random(291)
        for n in range(1,8):
            for _ in range(90):
                unary=[rng.randrange(-10,11) for i in range(n)]
                links=[(i,j,rng.randrange(1,8))
                       for i in range(n) for j in range(i+1,n)
                       if rng.randrange(2)]
                energy=lambda a:sum(c*v for c,v in zip(unary,a))+sum(
                    w*(a[i]!=a[j]) for i,j,w in links)
                actual=mincut(unary,links)
                expected=min(energy(a) for a in product((0,1),repeat=n))
                self.assertEqual(energy(actual),expected)

    def test_target_ten_anti_coordination_tables(self):
        # Direct original winner physics: two flexible long hands
        # (one ten each) and zero/one forced short ten.
        from h128_four_true_prior import winner
        a,b=(6,10),(7,10)
        for s in (0,1):
            h2=(10,) if s else (3,)
            h3=(4,)
            pay={(i,j):winner(10,a,b,h2,h3,
                               10 if i else 6,10 if j else 7)
                 for i,j in product((0,1),repeat=2)}
            if s==0:
                self.assertEqual(tuple(pay[x] for x in ((0,0),(0,1),(1,0),(1,1))),
                                 (0,1,1,0))
            else:
                self.assertEqual(tuple(pay[x] for x in ((0,0),(0,1),(1,0),(1,1))),
                                 (1,1,1,0))
            self.assertGreaterEqual(pay[0,1]+pay[1,0],
                                    pay[0,0]+pay[1,1])

    def test_original_four_unchanged_public_opening(self):
        for k in range(45):
            seed=2034917000+k
            hands=deal(4,Random(seed))
            self.assertEqual(tuple(map(len,hands)),(8,8,7,7))
            x,hx=play(hands,H262CoherentFour(),Random(seed+10000000),
                       trace=True,cards_per_turn=1)
            y,hy=play(hands,H291GraphCutFour(),Random(seed+10000000),
                       trace=True,cards_per_turn=1)
            self.assertEqual(hx[:TERMINAL],hy[:TERMINAL])
            for won,history in ((x,hx),(y,hy)):
                self.assertEqual(independent_replay(hands,history)>10,won)
                for ri,(_before,moves,_after) in enumerate(history):
                    self.assertEqual(tuple(s for s,_ in moves),
                                     tuple(s for s,h in enumerate(hands)
                                           if len(h)>ri))

    def test_exact_original_mass_and_global_score(self):
        target10=0;positive=0
        for k in range(110):
            seed=2034916000+k
            hands=deal(4,Random(seed))
            _won,history=play(hands,H262CoherentFour(),Random(seed+10000000),
                              trace=True,cards_per_turn=1)
            if len(history)<=TERMINAL:continue
            public=tuple(history[:TERMINAL])
            incumbent,old=h262_plan(public)
            contender,new=h291_plan(public)
            self.assertEqual(old[0],new[0])
            self.assertEqual(old[1],new[1])
            self.assertEqual(old[2],new[3])
            self.assertGreaterEqual(new[2],old[2])
            if public[-1][2]==10:
                target10+=1
                self.assertGreaterEqual(new[4],0)
                positive+=int(new[2]>old[2])
            remaining=[list(h) for h in hands]
            for _t,moves,_a in public:
                for s,v in moves:remaining[s].remove(v)
            for s in (0,1):
                own=tuple(sorted(remaining[s]))
                self.assertIn(own,contender[s])
                self.assertIn(contender[s][own],own)
        print("H291_SKEPTIC target10",target10,"strict_improvement",positive)

if __name__=="__main__":
    unittest.main()
